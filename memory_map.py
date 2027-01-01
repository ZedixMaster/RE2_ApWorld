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

# --- Pickup Flags ------------------------------------------------------------

PICKUP_FLAGS_ADDRESS = 0x0D48BC
PICKUP_FLAGS_SIZE = 64

RECEIVED_COUNT_ADDRESS = 0x0D48F8       # Unused address to keep track of collected items
RECEIVED_COUNT_SIZE = 2

# --- Item Box ---------------------------------------------------------------

ITEM_BOX_ADDRESS = 0x0D4A68
ITEM_BOX_SLOT_COUNT = 64
ITEM_BOX_SLOT_SIZE = 4
ITEM_BOX_SIZE = ITEM_BOX_SLOT_SIZE * ITEM_BOX_SLOT_COUNT

# --- Inventory --------------------------------------------------------------

INVENTORY_ADDRESS = 0x0D4A3C
INVENTORY_SLOT_COUNT = 8
INVENTORY_SLOT_SIZE = 4
INVENTORY_SIZE = INVENTORY_SLOT_SIZE * INVENTORY_SLOT_COUNT

# --- Room Information -------------------------------------------------------

STAGE_ADDRESS = 0x0D481C
ROOM_ADDRESS = 0x0D481E
AOT_POINTER_TABLE_ADDRESS = 0x0CE558
AOT_POINTER_SIZE = 4

# --- Status Flag Information --------------------------------------------------------

STATUS_FLAG_ADDRESS = 0x0CFB75

GOAL_FLAG_MASK = 0x02
GOAL_STAGE = 6
GOAL_ROOM = 0x00

MENU_FLAG_ADDRESS = 0x0CFB75
MENU_OPEN_MASK = 0x40

# --- Turntable Return Route --------------------------------------------------

TURNTABLE_DOWN_ADDRESS = 0x0D4863
TURNTABLE_DOWN_MASK = 0x10
TURNTABLE_BOSS_BEATEN_ADDRESS = 0x0D489D
TURNTABLE_BOSS_BEATEN_MASK = 0x01
FACTORY_TURNTABLE_YARD = (4, 0x04)
LAB_ELEVATOR_AREA = (5, 0x06)
