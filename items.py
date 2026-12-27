from __future__ import annotations

from typing import NamedTuple, TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import RE2World


class ItemData(NamedTuple):
    ap_id: int
    native_id: int
    amount: int
    classification: ItemClassification

ITEM_TABLE = {
    "Green Herb": ItemData(1000, 0x26, 1, ItemClassification.filler),
    "Red Herb": ItemData(1001, 0x27, 1, ItemClassification.filler),
    "Blue Herb": ItemData(1002, 0x28, 1, ItemClassification.filler)
}

ITEM_NAME_TO_ID = { name: data.ap_id for name, data in ITEM_TABLE.items() }

ITEM_ID_TO_DATA = { data.ap_id: data for data in ITEM_TABLE.values() }


class RE2Item(Item):
    game = "Resident Evil 2"


def create_all_items(world: RE2World) -> None:
    itempool: list[Item] = [
        world.create_item("Green Herb"),
        world.create_item("Red Herb"),
        world.create_item("Blue Herb"),
    ]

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
