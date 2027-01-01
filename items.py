from __future__ import annotations

from typing import NamedTuple, TYPE_CHECKING

from BaseClasses import Item, ItemClassification

from . import locations

if TYPE_CHECKING:
    from .world import RE2World


class ItemData(NamedTuple):
    ap_id: int
    native_id: int
    amount: int
    classification: ItemClassification


def item_name(native_id: int, amount: int) -> str:
    if native_id in STACKABLE_ITEMS:
        name = NATIVE_ITEM_NAMES[native_id] + f" x{amount}"
    else:
        name = NATIVE_ITEM_NAMES[native_id]

    return name


def item_ap_id(native_id: int, amount: int) -> int:
    ap_id = 2000 + (native_id * 256)

    if native_id in STACKABLE_ITEMS:
        ap_id += amount

    return ap_id


def item_classification(native_id: int) -> ItemClassification:
    classification = ItemClassification.filler

    if native_id in PROGRESSION_ITEMS:
        classification = ItemClassification.progression
    elif native_id in USEFUL_ITEMS:
        classification = ItemClassification.useful

    return classification


def build_item_table() -> dict[str, ItemData]:
    item_table: dict[str, ItemData] = {}

    for data in locations.LOCATION_TABLE.values():
        native_id = data.vanilla_native_id
        amount = data.vanilla_amount
        name = item_name(native_id, amount)

        if name in item_table and amount < item_table[name].amount:
            continue

        item = ItemData(item_ap_id(native_id, amount), native_id, amount, item_classification(native_id))

        item_table[name] = item

    return item_table


NATIVE_ITEM_NAMES = { 
    0x01: "Knife", 0x02: "H&K VP70", 0x03: "Browning HP", 0x04: "H&K VP70 Burst",
    0x05: "Desert Eagle 50A.E", 0x06: "Desert Eagle 50A.E Custom", 0x07: "Remington M1100-P", 0x08: "Remington M1100",
    0x09: "Grenade Launcher (Explosive)", 0x0A: "Grenade Launcher (Flame)", 0x0B: "Grenade Launcher (Acid)",
    0x0C: "Bow Gun", 0x0D: "Colt S.A.A.", 0x0E: "Sparkshot", 0x0F: "MAC11 Sub Machine Gun", 0x10: "Flamethrower",
    0x11: "Rocket Launcher", 0x12: "Gatling Gun", 0x13: "Beretta", 0x14: "Handgun Bullets",
    0x15: "Shotgun Shells", 0x16: "Magnum Bullets", 0x18: "Grenade Rounds",
    0x19: "Flame Rounds", 0x1A: "Acid Rounds", 0x1B: "Machinegun Bullets",
    0x1D: "Bowgun Bolts", 0x1E: "Ink Ribbon", 0x1F: "Small Key", 0x20: "Handgun Parts",
    0x21: "Magnum Parts", 0x22: "Shotgun Parts", 0x23: "First Aid Spray", 
    0x26: "Green Herb", 0x27: "Red Herb", 0x28: "Blue Herb",
    0x29: "Mixed Herb (G+G)", 0x2A: "Mixed Herb (G+R)", 0x2B: "Mixed Herb (G+B)",
    0x2C: "Mixed Herb (G+G+G)", 0x2D: "Mixed Herb (G+G+B)", 0x2E: "Mixed Herb (G+R+B)",
    0x2F: "Lighter", 0x30: "Lockpick", 0x31: "Photo (Sherry)", 0x32: "Valve Handle",
    0x33: "Red Jewel", 0x34: "Red Card Key", 0x35: "Blue Card Key", 0x36: "Serpent Stone",
    0x37: "Jaguar Stone", 0x38: "Blue Stone (Left)", 0x39: "Blue Stone (Right)", 0x3A: "Eagle Stone",
    0x3B: "Bishop Plug", 0x3C: "Rook Plug", 0x3D: "Knight Plug", 0x3E: "King Plug",
    0x3F: "Weapon Storage Key", 0x40: "Detonator", 0x41: "Plastic Bomb", 0x42: "Bomb & Det",
    0x43: "Crank", 0x44: "Film A", 0x45: "Film B", 0x46: "Film C", 0x47: "Unicorn Medal",
    0x48: "Eagle Medal", 0x49: "Wolf Medal", 0x4A: "Cog", 0x4B: "Manhole Opener",
    0x4C: "Main Fuse", 0x4D: "Fuse Case", 0x4E: "Vaccine", 0x4F: "Vaccine Cartridge",
    0x50: "Film D", 0x51: "Vaccine Base", 0x52: "G-Virus", 0x53: "Special Key",
    0x54: "Joint Plug (Blue)", 0x55: "Joint Plug (Red)", 0x56: "Cord", 0x57: "Photo (Ada)",
    0x58: "Cabin Key", 0x59: "Spade Key", 0x5A: "Diamond Key", 0x5B: "Heart Key",
    0x5C: "Club Key", 0x5D: "Down Key", 0x5E: "Up Key", 0x5F: "Power Room Key",
    0x60: "MO Disk", 0x61: "Umbrella Key Card", 0x62: "Master Key", 0x63: "Platform Key",
}


STACKABLE_ITEMS = {
    *range(0x14, 0x1F)
}


STACK_LIMITS = {
    0x14: 250,
    0x15: 250,
    0x16: 250,
    0x1E: 250,
    0x1F: 250
}


USEFUL_ITEMS = {
    0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09, 0x0A, 0x0B, 0x0C, 0x0D, 0x0E, 0x0F, 0x11, 0x12, 0x13, 0x22, 0x20, 0x21
}


PROGRESSION_ITEMS = {
    0x1F, 0x10, *range(0x2F, 0x44), *range(0x47, 0x52), 0x54, 0x55, *range(0x58, 0x64)
}


ITEM_TABLE = build_item_table()

ITEM_NAME_TO_ID = { name: data.ap_id for name, data in ITEM_TABLE.items() }

ITEM_ID_TO_DATA = { data.ap_id: data for data in ITEM_TABLE.values() }


class RE2Item(Item):
    game = "Resident Evil 2"


def create_all_items(world: RE2World) -> None:
    itempool: list[Item] = [ world.create_item(item_name(data.vanilla_native_id, data.vanilla_amount)) for data in locations.LOCATION_TABLE.values() ]

    number_of_items = len(itempool)
    needed_filler_count = len(world.multiworld.get_unfilled_locations(world.player)) - number_of_items

    for _ in range(needed_filler_count):
        itempool.append(world.create_filler())

    world.multiworld.itempool += itempool


def create_item_with_correct_classification(world: RE2World, name: str) -> RE2Item:
    item_data = ITEM_TABLE[name]

    return RE2Item(name, item_data.classification, item_data.ap_id, world.player)


def get_random_filler_item_name(world: RE2World) -> str:
    return "Green Herb"
