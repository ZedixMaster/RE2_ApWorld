from __future__ import annotations

import logging
from typing import NamedTuple, TYPE_CHECKING

from worlds import _bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient

from . import memory_map as ram, flags, locations, items, aot

if TYPE_CHECKING:
    from worlds._bizhawk.context import BizHawkClientContext

logger = logging.getLogger("Client")


def find_empty_box_slot(item_box_bytes: bytes) -> int | None:
    for slot_index in range(ram.ITEM_BOX_SLOT_COUNT):
        start = slot_index * ram.ITEM_BOX_SLOT_SIZE
        end = start + ram.ITEM_BOX_SLOT_SIZE

        byte_range = item_box_bytes[start:end]
        if byte_range == bytes(ram.ITEM_BOX_SLOT_SIZE):
            return slot_index

    return None


class RewriteTarget(NamedTuple):
    location: locations.LocationData
    address: int
    opcode: int
    item_offset: int


class RE2Client(BizHawkClient):
    game = "Resident Evil 2"
    system = "PSX"
    patch_suffix = None

    async def validate_rom(self, ctx: BizHawkClientContext) -> bool:
        ram_validation = [(ram.FLAG_TABLE_ADDRESS, len(ram.FLAG_TABLE_SIGNATURE_BYTES), ram.MAIN_RAM)]
        try:
            flag_bytes = await bizhawk.read(ctx.bizhawk_ctx, ram_validation)

            if flag_bytes[0] != ram.FLAG_TABLE_SIGNATURE_BYTES:
                return False
        except bizhawk.RequestFailedError:
            return False

        ctx.game = self.game
        ctx.items_handling = 0b111
        ctx.want_slot_data = True

        return True

    async def game_watcher(self, ctx: BizHawkClientContext) -> None:
        if ctx.slot is None:
            return

        # Guards checking if the right scenario and difficulty were selected, also using the lighter to determine if in game
        ram_ranges = [
            (ram.LIGHTER_SLOT_ADDRESS, len(ram.IN_GAME_LIGHTER_BYTES), ram.MAIN_RAM),
            (ram.DIFFICULTY_ADDRESS, 1, ram.MAIN_RAM),
            (ram.CHARACTER_SCENARIO_ADDRESS, 1, ram.MAIN_RAM),
            (ram.PICKUP_FLAGS_ADDRESS, ram.PICKUP_FLAGS_SIZE, ram.MAIN_RAM),
            (ram.RECEIVED_COUNT_ADDRESS, ram.RECEIVED_COUNT_SIZE, ram.MAIN_RAM),
            (ram.ITEM_BOX_ADDRESS, ram.ITEM_BOX_SIZE, ram.MAIN_RAM),
            (ram.STAGE_ADDRESS, 1, ram.MAIN_RAM),
            (ram.ROOM_ADDRESS, 1, ram.MAIN_RAM)
        ]

        # Check if bizhawk reads addresses successfully
        try:
            lighter, difficulty, scenario, pickup_flags, received_count_bytes, box, stage, room = await bizhawk.read(ctx.bizhawk_ctx, ram_ranges)
        except bizhawk.RequestFailedError:
            return

        if lighter != ram.IN_GAME_LIGHTER_BYTES:
            return
        
        if difficulty[0] != ram.NORMAL_DIFFICULTY:
            return
        
        if scenario[0] & ram.CLAIRE_OR_B_MASK:
            return

        # Remove vanilla item from rooms before delivery
        await self.rewrite_vanilla_pickups(ctx, stage[0], room[0])

        # Send checks and deliver items when check is performed
        await self.send_new_checks(ctx, pickup_flags)
        await self.deliver_next_item(ctx, received_count_bytes, box)

    async def deliver_next_item(self, ctx: BizHawkClientContext, received_count_bytes: bytes, item_box: bytes) -> None:
        received_count = int.from_bytes(received_count_bytes, "little")

        if received_count >= len(ctx.items_received):
            return

        next_item_id = ctx.items_received[received_count].item
        item_data = items.ITEM_ID_TO_DATA[next_item_id]

        slot_index = find_empty_box_slot(item_box)
        if slot_index is None:
            return

        slot_address = ram.ITEM_BOX_ADDRESS + slot_index * ram.ITEM_BOX_SLOT_SIZE
        new_count_bytes = (received_count + 1).to_bytes(ram.RECEIVED_COUNT_SIZE, "little")

        write_list = [
            (slot_address, [item_data.native_id, item_data.amount, 0, 0], ram.MAIN_RAM),
            (ram.RECEIVED_COUNT_ADDRESS, new_count_bytes, ram.MAIN_RAM)
        ]

        guard_list = [
            (ram.RECEIVED_COUNT_ADDRESS, received_count_bytes, ram.MAIN_RAM),
            (slot_address, bytes(ram.ITEM_BOX_SLOT_SIZE), ram.MAIN_RAM)
        ]

        try:
            # Write only if the counter is the same and the item box slot is still empty
            await bizhawk.guarded_write(ctx.bizhawk_ctx, write_list, guard_list)
        except bizhawk.RequestFailedError:
            return

    async def send_new_checks(self, ctx: BizHawkClientContext, pickup_flags: bytes) -> None:
        checked_location_ids = []
        for data in locations.LOCATION_TABLE.values():
            index = flags.flag_index_for(data.stage, data.gid)
            if flags.is_flag_set(pickup_flags, index):
                checked_location_ids.append(data.ap_id)

        await ctx.check_locations(checked_location_ids)

    async def rewrite_vanilla_pickups(self, ctx: BizHawkClientContext, stage: int, room: int) -> None:
        # Build list of locations in the room, if none then return
        location_list: list[locations.LocationData] = []
        for location in locations.LOCATION_TABLE.values():
            if location.stage == stage and location.room == room:
                location_list.append(location)

        if not location_list:
            return

        read_list = []
        for location in location_list:
            read_list.append((ram.AOT_POINTER_TABLE_ADDRESS + location.aot_id * ram.AOT_POINTER_SIZE, ram.AOT_POINTER_SIZE, ram.MAIN_RAM))

        try:
            pointer_results = await bizhawk.read(ctx.bizhawk_ctx, read_list)
        except bizhawk.RequestFailedError:
            return

        # Use zip as the results come back in the same order as the locations, some items have reset locations
        targets: list[RewriteTarget] = []
        for location, result in zip(location_list, pointer_results):
            opcode_address = aot.opcode_address_from_pointer(result)
            if opcode_address is not None:
                targets.append(RewriteTarget(location, opcode_address, aot.ITEM_AOT_OPCODE, aot.ITEM_TYPE_OFFSET))

                if location.reset_offset is not None:
                    targets.append(RewriteTarget(location, opcode_address + location.reset_offset, aot.ITEM_AOT_RESET_OPCODE, aot.RESET_ITEM_TYPE_OFFSET))

        if not targets:
            return

        instruction_reads = []
        for target in targets:
            instruction_reads.append((target.address, target.item_offset + aot.ITEM_BYTES_SIZE, ram.MAIN_RAM))

        try:
            instruction_results = await bizhawk.read(ctx.bizhawk_ctx, instruction_reads)
        except bizhawk.RequestFailedError:
            return

        for target, instruction in zip(targets, instruction_results):
            vanilla_bytes = aot.item_bytes(target.location.vanilla_native_id, target.location.vanilla_amount)

            if instruction[0] != target.opcode:
                continue

            if instruction[1] != target.location.aot_id:
                continue

            if instruction[target.item_offset:] != vanilla_bytes:
                continue

            item_address = target.address + target.item_offset

            write_list = [
                (item_address, aot.PLACEHOLDER_ITEM_BYTES, ram.MAIN_RAM)
            ]

            guard_list = [
                (target.address, instruction[:2], ram.MAIN_RAM),
                (item_address, vanilla_bytes, ram.MAIN_RAM)
            ]

            try:
                # Use Guarded write to protect from door transitions confusing a different room's instructions
                await bizhawk.guarded_write(ctx.bizhawk_ctx, write_list, guard_list)
            except bizhawk.RequestFailedError:
                return
