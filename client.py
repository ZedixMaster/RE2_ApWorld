from __future__ import annotations

from typing import TYPE_CHECKING

from worlds import _bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient

from . import memory_map as ram

if TYPE_CHECKING:
    from worlds._bizhawk.context import BizHawkClientContext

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
        pass
