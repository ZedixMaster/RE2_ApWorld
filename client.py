from __future__ import annotations

from typing import TYPE_CHECKING

from worlds import _bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient

if TYPE_CHECKING:
    from worlds._bizhawk.context import BizHawkClientContext

# Constants
MAIN_RAM = "MainRAM"
FLAG_TABLE_ADDRESS = 0x0A78C8
FLAG_TABLE_SIGNATURE_BYTES = bytes([0x74, 0xFB, 0x0C, 0x80, 0xD8, 0xFB, 0x0C, 0x80, 0xDC, 0xFB, 0x0C, 0x80])


class RE2Client(BizHawkClient):
    game = "Resident Evil 2"
    system = "PSX"
    patch_suffix = None

    async def validate_rom(self, ctx: BizHawkClientContext) -> bool:
        ram_validation = [(FLAG_TABLE_ADDRESS, len(FLAG_TABLE_SIGNATURE_BYTES), MAIN_RAM)]
        try:
            flag_bytes = await bizhawk.read(ctx.bizhawk_ctx, ram_validation)

            if flag_bytes[0] != FLAG_TABLE_SIGNATURE_BYTES:
                return False
        except bizhawk.RequestFailedError:
            return False

        ctx.game = self.game
        ctx.items_handling = 0b111
        ctx.want_slot_data = True

        return True

    async def game_watcher(self, ctx: BizHawkClientContext) -> None:
        pass
