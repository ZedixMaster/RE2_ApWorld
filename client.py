from __future__ import annotations

import logging

from NetUtils import ClientStatus, NetworkItem
from typing import TYPE_CHECKING, NamedTuple

from worlds import _bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient

from . import memory_map as ram, flags, locations, items, aot, doors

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


def find_inventory_slot(inventory_bytes: bytes, native_id: int, amount: int) -> int | None:
    first_empty_slot = None

    for slot_index in range(ram.INVENTORY_SLOT_COUNT):
        start = slot_index * ram.INVENTORY_SLOT_SIZE
        end = start + ram.INVENTORY_SLOT_SIZE

        slot_record = inventory_bytes[start:end]
        if (slot_record[0] == native_id and slot_record[1] + amount <= items.STACK_LIMITS.get(native_id, 0)):
            return slot_index
        elif slot_record == bytes(ram.INVENTORY_SLOT_SIZE) and first_empty_slot is None:
            first_empty_slot = slot_index

    return first_empty_slot


def goes_to_inventory(item: NetworkItem, slot: int) -> bool:
    return item.location == -2 or (item.location >= 0 and item.player == slot)


class RewriteTarget(NamedTuple):
    location: locations.LocationData
    address: int
    opcode: int
    item_offset: int

    @property
    def item_address(self) -> int:
        return self.address + self.item_offset

    @property
    def vanilla_bytes(self) -> bytes:
        return aot.item_bytes(self.location.vanilla_native_id, self.location.vanilla_amount)


# Each location gets a target for the item with a 4E opcode, and a 46 if it has a reset offset.  Null pointers are skipped
def build_rewrite_targets(location_list: list[locations.LocationData], pointer_results: list[bytes]) -> list[RewriteTarget]:
    targets: list[RewriteTarget] = []
    for location, pointer_bytes in zip(location_list, pointer_results):
        opcode_address = aot.opcode_address_from_pointer(pointer_bytes)
        if opcode_address is not None:
            targets.append(RewriteTarget(location, opcode_address, aot.ITEM_AOT_OPCODE, aot.ITEM_TYPE_OFFSET))

            if location.reset_offset is not None:
                targets.append(RewriteTarget(location, opcode_address + location.reset_offset, aot.ITEM_AOT_RESET_OPCODE, aot.RESET_ITEM_TYPE_OFFSET))

    return targets


def is_vanilla(target: RewriteTarget, instruction: bytes) -> bool:
    return instruction[0] == target.opcode and instruction[1] == target.location.aot_id and instruction[target.item_offset:target.item_offset + aot.ITEM_TYPE_SIZE] == target.vanilla_bytes[:aot.ITEM_TYPE_SIZE]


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

        ram_ranges = [
            (ram.LIGHTER_SLOT_ADDRESS, len(ram.IN_GAME_LIGHTER_BYTES), ram.MAIN_RAM),
            (ram.DIFFICULTY_ADDRESS, 1, ram.MAIN_RAM),
            (ram.CHARACTER_SCENARIO_ADDRESS, 1, ram.MAIN_RAM),
            (ram.PICKUP_FLAGS_ADDRESS, ram.PICKUP_FLAGS_SIZE, ram.MAIN_RAM),
            (ram.RECEIVED_COUNT_ADDRESS, ram.RECEIVED_COUNT_SIZE, ram.MAIN_RAM),
            (ram.ITEM_BOX_ADDRESS, ram.ITEM_BOX_SIZE, ram.MAIN_RAM),
            (ram.INVENTORY_ADDRESS, ram.INVENTORY_SIZE, ram.MAIN_RAM),
            (ram.STAGE_ADDRESS, 1, ram.MAIN_RAM),
            (ram.ROOM_ADDRESS, 1, ram.MAIN_RAM),
            (ram.STATUS_FLAG_ADDRESS, 1, ram.MAIN_RAM),
            (ram.TURNTABLE_DOWN_ADDRESS, 1, ram.MAIN_RAM),
            (ram.TURNTABLE_BOSS_BEATEN_ADDRESS, 1, ram.MAIN_RAM)
        ]

        try:
            lighter, difficulty, scenario, pickup_flags, received_count_bytes, item_box, inventory, stage, room, status_flags, turntable_down, turntable_boss_beaten = await bizhawk.read(ctx.bizhawk_ctx, ram_ranges)
        except bizhawk.RequestFailedError:
            return


        # Guards checking if the right scenario and difficulty were selected, also using the lighter to determine if in game
        if lighter != ram.IN_GAME_LIGHTER_BYTES:
            return
        
        if difficulty[0] != ram.NORMAL_DIFFICULTY:
            return
        
        if scenario[0] & ram.CLAIRE_OR_B_MASK:
            return

        # Rewrite Doors for turntable to go factory -> lab, and vice versa
        await doors.rewrite_turntable_doors(ctx, stage[0], room[0], turntable_boss_beaten)

        # Ensure turntable has a return route
        await self.keep_turntable_two_way(ctx, stage[0], room[0], turntable_down, turntable_boss_beaten)

        # Replace vanilla items with the randomized pickup
        await self.rewrite_vanilla_pickups(ctx, stage[0], room[0])

        # Send checks and deliver items when check is performed
        await self.send_new_checks(ctx, pickup_flags)
        await self.deliver_next_item(ctx, received_count_bytes, status_flags, item_box, inventory)

        # Check if player reached goal (LEON A ONLY RN)
        await self.check_goal(ctx, status_flags, stage[0], room[0])

    async def deliver_next_item(self, ctx: BizHawkClientContext, received_count_bytes: bytes, status_flags: bytes, item_box: bytes, inventory: bytes) -> None:
        received_count = int.from_bytes(received_count_bytes, "little")

        if received_count >= len(ctx.items_received):
            return

        write_list = []
        guard_list = []

        next_item = ctx.items_received[received_count]
        item_data = items.ITEM_ID_TO_DATA[next_item.item]

        if goes_to_inventory(next_item, ctx.slot) and (slot_index := find_inventory_slot(inventory, item_data.native_id, item_data.amount)) is not None:
            # If menu is open, deliver item on next tick.  Only deliver if menu is closed
            if (status_flags[0] & ram.MENU_OPEN_MASK) != 0:
                return
            
            logger.info(f"{ctx.item_names.lookup_in_game(next_item.item)} -> inventory")

            current_record = inventory[slot_index * ram.INVENTORY_SLOT_SIZE:slot_index * ram.INVENTORY_SLOT_SIZE + ram.INVENTORY_SLOT_SIZE]
            slot_address = ram.INVENTORY_ADDRESS + slot_index * ram.INVENTORY_SLOT_SIZE

            if current_record == bytes(ram.INVENTORY_SLOT_SIZE):
                new_record = [item_data.native_id, item_data.amount, 0, 0]
            else:
                new_record = bytes([item_data.native_id, current_record[1] + item_data.amount]) + current_record[2:]

            guard = current_record
            guard_list.append((ram.MENU_FLAG_ADDRESS, status_flags, ram.MAIN_RAM))
        else:
            slot_index = find_empty_box_slot(item_box)
            if slot_index is None:
                return

            logger.info(f"{ctx.item_names.lookup_in_game(next_item.item)} -> item box")

            slot_address = ram.ITEM_BOX_ADDRESS + slot_index * ram.ITEM_BOX_SLOT_SIZE
            new_record = [item_data.native_id, item_data.amount, 0, 0]
            guard = bytes(ram.ITEM_BOX_SLOT_SIZE)

        new_count_bytes = (received_count + 1).to_bytes(ram.RECEIVED_COUNT_SIZE, "little")

        write_list.append((slot_address, new_record, ram.MAIN_RAM))
        write_list.append((ram.RECEIVED_COUNT_ADDRESS, new_count_bytes, ram.MAIN_RAM))

        guard_list.append((ram.RECEIVED_COUNT_ADDRESS, received_count_bytes, ram.MAIN_RAM))
        guard_list.append((slot_address, guard, ram.MAIN_RAM))

        try:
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
        location_list = locations.locations_in_room(stage, room)

        if not location_list:
            return

        read_list = []
        for location in location_list:
            read_list.append((ram.AOT_POINTER_TABLE_ADDRESS + location.aot_id * ram.AOT_POINTER_SIZE, ram.AOT_POINTER_SIZE, ram.MAIN_RAM))

        try:
            pointer_results = await bizhawk.read(ctx.bizhawk_ctx, read_list)
        except bizhawk.RequestFailedError:
            return

        targets = build_rewrite_targets(location_list, pointer_results)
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
            if not is_vanilla(target, instruction):
                continue

            write_list = [
                (target.item_address, aot.PLACEHOLDER_ITEM_BYTES, ram.MAIN_RAM)
            ]

            guard_list = [
                (target.address, instruction[:2], ram.MAIN_RAM),
                (target.item_address, instruction[target.item_offset:], ram.MAIN_RAM)
            ]

            try:
                # Use Guarded write to protect from door transitions confusing a different room's instructions
                await bizhawk.guarded_write(ctx.bizhawk_ctx, write_list, guard_list)
            except bizhawk.RequestFailedError:
                return

    async def check_goal(self, ctx: BizHawkClientContext, status_flags: bytes, stage: int, room: int) -> None:
        goal_reached = not ctx.finished_game and (status_flags[0] & ram.GOAL_FLAG_MASK) != 0 and stage == ram.GOAL_STAGE and room == ram.GOAL_ROOM

        if goal_reached:
            await ctx.send_msgs([{"cmd": "StatusUpdate", "status": ClientStatus.CLIENT_GOAL}])
            ctx.finished_game = True

    async def keep_turntable_two_way(self, ctx: BizHawkClientContext, stage: int, room: int, turntable_down_byte: bytes, turntable_boss_flag_byte: bytes) -> None:
        if (turntable_boss_flag_byte[0] & ram.TURNTABLE_BOSS_BEATEN_MASK) == 0 or ((stage, room) not in [ram.FACTORY_TURNTABLE_YARD, ram.LAB_ELEVATOR_AREA]):
            return

        should_be_down = (stage, room) == ram.FACTORY_TURNTABLE_YARD
        is_down = (turntable_down_byte[0] & ram.TURNTABLE_DOWN_MASK) != 0

        # If turntable is in correct position, do nothing
        if is_down == should_be_down:
            return

        if should_be_down:
            new_turntable_value = turntable_down_byte[0] | ram.TURNTABLE_DOWN_MASK
        else:
            new_turntable_value = turntable_down_byte[0] & ~ram.TURNTABLE_DOWN_MASK & 0xFF

        # Initiate guarded write if stage and room check out and if turntable is in the same position
        write_list = [
            (ram.TURNTABLE_DOWN_ADDRESS, bytes([new_turntable_value]), ram.MAIN_RAM)
        ]

        guard_list = [
            (ram.TURNTABLE_DOWN_ADDRESS, turntable_down_byte, ram.MAIN_RAM),
            (ram.STAGE_ADDRESS, bytes([stage]), ram.MAIN_RAM),
            (ram.ROOM_ADDRESS, bytes([room]), ram.MAIN_RAM)
        ]

        try:
            await bizhawk.guarded_write(ctx.bizhawk_ctx, write_list, guard_list)
        except bizhawk.RequestFailedError:
            return
