from __future__ import annotations

from typing import TYPE_CHECKING, NamedTuple

from worlds import _bizhawk as bizhawk

from . import aot
from . import memory_map as ram

if TYPE_CHECKING:
    from worlds._bizhawk.context import BizHawkClientContext


class DoorRewrite(NamedTuple):
    stage: int
    room: int
    aot_id: int
    vanilla_destination: bytes
    new_destination: bytes


TURNTABLE_DOOR_REWRITES = [
    DoorRewrite(5, 0x06, 0, bytes.fromhex("18 D0 00 00 E7 9D 38 08 04 05 00 00"), bytes.fromhex("C0 33 F8 F8 06 C0 98 FD 04 04 07 01")),
    DoorRewrite(4, 0x04, 1, bytes.fromhex("19 D1 00 00 72 9D F8 07 04 05 00 00"), bytes.fromhex("FA 32 F8 F8 3D BF 20 01 05 06 08 01")),
]


async def rewrite_turntable_doors(ctx: BizHawkClientContext, stage: int, room: int, boss_byte: bytes) -> None:
    if (boss_byte[0] & ram.TURNTABLE_BOSS_BEATEN_MASK) == 0:
        return

    read_list =[] 
    matching_doors = []
    for door in TURNTABLE_DOOR_REWRITES:
        if (door.stage, door.room) != (stage, room):
            continue

        read_list.append((ram.AOT_POINTER_TABLE_ADDRESS + door.aot_id * ram.AOT_POINTER_SIZE, ram.AOT_POINTER_SIZE, ram.MAIN_RAM))
        matching_doors.append(door)

    if not read_list:
        return

    try:
        pointer_results = await bizhawk.read(ctx.bizhawk_ctx, read_list)
    except bizhawk.RequestFailedError:
        return

    targets = zip(matching_doors, pointer_results)
    for door, pointer_bytes in targets:
        address = aot.opcode_address_from_pointer(pointer_bytes)
        if address is None:
            continue

        try:
            record = (await bizhawk.read(ctx.bizhawk_ctx, [(address, aot.DOOR_DESTINATION_SIZE + aot.DOOR_DESTINATION_OFFSET, ram.MAIN_RAM)]))[0]
        except bizhawk.RequestFailedError:
            return
        
        if record[0] == aot.DOOR_AOT_OPCODE and record[1] == door.aot_id and record[aot.DOOR_DESTINATION_OFFSET:] == door.vanilla_destination:
            write_list = [
                (address + aot.DOOR_DESTINATION_OFFSET, door.new_destination, ram.MAIN_RAM)
            ]

            guard_list = [
                (address, record[:2], ram.MAIN_RAM),
                (address + aot.DOOR_DESTINATION_OFFSET, door.vanilla_destination, ram.MAIN_RAM),
                (ram.STAGE_ADDRESS, bytes([stage]), ram.MAIN_RAM),
                (ram.ROOM_ADDRESS, bytes([room]), ram.MAIN_RAM)
            ]

            try:
                await bizhawk.guarded_write(ctx.bizhawk_ctx, write_list, guard_list)
            except bizhawk.RequestFailedError:
                return
