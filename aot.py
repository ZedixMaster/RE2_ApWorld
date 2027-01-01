# Covers room objects in RAM, pointer table format (CPU address +2)
RAM_POINTER_BASE = 0x80000000
POINTER_TO_OPCODE_OFFSET = 2

# Item AOT
ITEM_AOT_OPCODE = 0x4E
ITEM_TYPE_OFFSET = 14
ITEM_BYTES_SIZE = 4
ITEM_TYPE_SIZE = 2
ITEM_AOT_READ_SIZE = ITEM_TYPE_OFFSET + ITEM_BYTES_SIZE
PLACEHOLDER_ITEM_BYTES = bytes(ITEM_BYTES_SIZE)
ITEM_AOT_RESET_OPCODE = 0x46
RESET_ITEM_TYPE_OFFSET = 4

# Door AOT
DOOR_AOT_OPCODE = 0x3B
DOOR_DESTINATION_OFFSET = 0xE
DOOR_DESTINATION_SIZE = 12


def opcode_address_from_pointer(pointer_bytes: bytes) -> int | None:
    pointer = int.from_bytes(pointer_bytes, "little")
    if pointer == 0:
        return None

    return pointer - RAM_POINTER_BASE - POINTER_TO_OPCODE_OFFSET


def item_bytes(native_id: int, amount: int) -> bytes:
    return native_id.to_bytes(2, "little") + amount.to_bytes(2, "little")
