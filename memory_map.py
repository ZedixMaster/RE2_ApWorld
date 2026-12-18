"""
RAM addresses for Resident Evil 2 - Dual Shock Version (USA Disc 1 Only)

All addresses are an offset into BizHawk's "MainRAM" module.
"""

MAIN_RAM = "MainRAM"

# --- Version Check ---------------------------------------------------------

FLAG_TABLE_ADDRESS = 0x0A78C8
FLAG_TABLE_SIGNATURE_BYTES = bytes([
    0x74, 0xFB, 0x0C, 0x80,
    0xD8, 0xFB, 0x0C, 0x80,
    0xDC, 0xFB, 0x0C, 0x80
])


# --- In Game Guards ---------------------------------------------------------

LIGHTER_SLOT_ADDRESS = 0x0D4A64
IN_GAME_LIGHTER_BYTES = bytes([0x2F, 0x01, 0x00, 0x00])
DIFFICULTY_ADDRESS = 0x0CFB74
NORMAL_DIFFICULTY = 0x40
CHARACTER_SCENARIO_ADDRESS = 0x0CFBDB
CLAIRE_OR_B_MASK =  0xC0
