from __future__ import annotations

from typing import NamedTuple, TYPE_CHECKING

from BaseClasses import ItemClassification, Location

from . import items

if TYPE_CHECKING:
    from .world import RE2World


class LocationData(NamedTuple):
    ap_id: int
    gid: int
    stage: int
    room: int
    aot_id: int
    vanilla_native_id: int
    vanilla_amount: int
    reset_offset: int | None = None     # Distance in RAM away from the item opcode that switches the item on


LOCATION_TABLE = {
    "Kendo Gun Shop - South East Counter": LocationData(1000, 1, 0, 0x01, 9, 0x14, 15),
    "Kendo Gun Shop - Back Door Shelves": LocationData(1001, 0, 0, 0x01, 8, 0x14, 15),
    "Kendo Gun Shop - Kendo's Body": LocationData(1002, 15, 0, 0x01, 11, 0x07, 4, 0xDE0)
}


LOCATION_NAME_TO_ID = { name: data.ap_id for name, data in LOCATION_TABLE.items() }


class RE2Location(Location):
    game = "Resident Evil 2"


def create_all_locations(world: RE2World) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: RE2World) -> None:
    city = world.get_region("City")
    city.add_locations(LOCATION_NAME_TO_ID, RE2Location)


def create_events(world: RE2World) -> None:
    city = world.get_region("City")
    city.add_event("Leon A Ending", "Victory", location_type=RE2Location, item_type=items.RE2Item)


def locations_in_room(stage: int, room: int) -> list[LocationData]:
    location_list: list[LocationData] = []
    for location in LOCATION_TABLE.values():
        if location.stage == stage and location.room == room:
            location_list.append(location)

    return location_list
