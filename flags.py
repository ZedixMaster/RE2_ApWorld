SECOND_FLAG_TABLE_STAGE = 4
SECOND_FLAG_TABLE_OFFSET = 256


def flag_index_for(stage: int, gid: int) -> int:
    if stage >= SECOND_FLAG_TABLE_STAGE:
        return gid + SECOND_FLAG_TABLE_OFFSET

    return gid


def is_flag_set(flag_bytes: bytes, flag_index: int) -> bool:
    start = (flag_index // 32) * 4
    end = start + 4

    flag = int.from_bytes(flag_bytes[start:end], "little")
    mask = 0x80000000 >> (flag_index % 32)

    return flag & mask != 0
