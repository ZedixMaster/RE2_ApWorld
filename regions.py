from __future__ import annotations

from typing import TYPE_CHECKING, NamedTuple

from BaseClasses import Region
from rule_builder.rules import Has, HasAll, Rule

if TYPE_CHECKING:
    from . import locations
    from .world import RE2World



class ConnectionData(NamedTuple):
    source: str
    target: str
    rule: Rule | None = None

ROOM_REGIONS = {
    # City
    (0, 0x00): "City", (0, 0x01): "City", (0, 0x02): "City", (0, 0x18): "City",
    (0, 0x19): "City", (0, 0x1A): "City", (0, 0x1B): "City", (0, 0x03): "City",

    # Entry: Marvin gives the Blue Card Key in the West Office, then that door locks behind Leon
    (1, 0x00): "Main Hall",

    # Blue Card Key
    (1, 0x01): "RPD West Wing", (1, 0x04): "RPD West Wing", (1, 0x05): "RPD West Wing",
    (1, 0x06): "RPD West Wing", (1, 0x07): "RPD West Wing", (1, 0x08): "RPD West Wing",
    (0, 0x0C): "RPD West Wing", (0, 0x14): "RPD West Wing", (0, 0x15): "RPD West Wing",

    (1, 0x0A): "RPD East Wing", (1, 0x0B): "RPD East Wing", (1, 0x0C): "RPD East Wing",
    (0, 0x16): "RPD East Wing",

    # Spade Key
    (1, 0x03): "File Storage",
    (0, 0x13): "RPD 2F", (0, 0x12): "RPD 2F", (0, 0x10): "RPD 2F", (0, 0x17): "RPD 2F",
    (0, 0x0F): "RPD 2F", (0, 0x11): "RPD 2F", (0, 0x0A): "RPD 2F",
    (0, 0x09): "Rooftop", (0, 0x08): "Rooftop", (0, 0x07): "Rooftop", (0, 0x06): "Rooftop",

    # Valve Handle
    (0, 0x0B): "Storage Room",

    # Diamond Key
    (1, 0x09): "Evidence Room",
    (1, 0x02): "West Office",
    (1, 0x0E): "Interrogation Room",

    # Heart Key
    (1, 0x0F): "RPD Basement", (1, 0x11): "RPD Basement", (1, 0x12): "RPD Basement",
    (1, 0x13): "RPD Basement", (1, 0x16): "RPD Basement", (1, 0x19): "RPD Basement",
    (1, 0x1A): "RPD Basement", (2, 0x01): "RPD Basement",

    # Club Key, Red Card Key
    (1, 0x0D): "Press Room",
    (1, 0x10): "Watchman's Room",
    (1, 0x15): "Autopsy Room",
    (1, 0x14): "Arms Storage",

    # Manhole Opener
    (2, 0x02): "Sewage Disposal", (2, 0x0B): "Sewage Disposal", (2, 0x03): "Sewage Disposal",
    (2, 0x0C): "Sewage Disposal",

    # Ada's first section
    (2, 0x05): "Ada Sewage Disposal", (2, 0x06): "Ada Sewage Disposal", (2, 0x07): "Ada Sewage Disposal",
    (2, 0x0D): "Ada Sewage Disposal",

    # Bishop, Rook, King and Knight Plugs
    (2, 0x04): "Sewers", (3, 0x02): "Sewers", (3, 0x03): "Sewers", (3, 0x04): "Sewers",
    (3, 0x05): "Sewers", (3, 0x07): "Sewers", (3, 0x0B): "Sewers",

    # Valve Handle - Water Pool
    (3, 0x08): "Sewers Water Pool Side", (3, 0x0A): "Sewers Water Pool Side",
    (3, 0x10): "Sewers Water Pool Side", (3, 0x09): "Sewers Water Pool Side",

    # Eagle and Wolf Medals
    (3, 0x0D): "Factory", (3, 0x0E): "Factory", (4, 0x00): "Factory", (4, 0x01): "Factory",
    (4, 0x02): "Factory", (4, 0x08): "Factory", (4, 0x03): "Factory", (4, 0x04): "Factory",
    (4, 0x05): "Factory",

    # Down Key
    (4, 0x09): "Laboratory", (5, 0x06): "Laboratory", (5, 0x07): "Laboratory",
    (5, 0x08): "Laboratory", (5, 0x11): "Laboratory", (5, 0x0B): "Laboratory", (5, 0x0C): "Laboratory",
    (5, 0x0D): "Laboratory", (5, 0x0A): "Laboratory",

    # Flamethrower
    (5, 0x09): "Sleeping Quarters B",

    # Main Fuse
    (5, 0x0E): "Laboratory B5", (5, 0x16): "Laboratory B5", (5, 0x12): "Laboratory B5",
    (5, 0x14): "Laboratory B5", (5, 0x15): "Laboratory B5",

    # Umbrella Key Card
    (5, 0x13): "Computer Room",
    (5, 0x10): "Active Treatment Room",

    # MO Disk, then the elevator down to the ending
    (5, 0x17): "Cargo Room",
    (6, 0x00): "Gate Platform"
}

LOCATION_REGION_OVERRIDES = {
    "Sewage Disposal - Cesspool Entrance: After Ada 1": "Ada Sewage Disposal"
}

CONNECTIONS = [
    ConnectionData("City", "Main Hall"),
    ConnectionData("Main Hall", "RPD West Wing"),
    ConnectionData("Main Hall", "RPD East Wing"),
    ConnectionData("RPD West Wing", "File Storage", Has("Spade Key")),
    ConnectionData("RPD West Wing", "RPD 2F", Has("Spade Key")),
    ConnectionData("RPD 2F", "Rooftop"),
    ConnectionData("RPD 2F", "Storage Room", Has("Valve Handle")),
    ConnectionData("RPD West Wing", "Evidence Room", Has("Diamond Key")),
    ConnectionData("Evidence Room", "West Office"),
    ConnectionData("RPD East Wing", "Interrogation Room", Has("Diamond Key")),
    ConnectionData("RPD East Wing", "RPD Basement", Has("Heart Key")),
    ConnectionData("RPD East Wing", "Press Room", Has("Club Key")),
    ConnectionData("RPD Basement", "Watchman's Room", Has("Club Key")),
    ConnectionData("RPD Basement", "Autopsy Room", Has("Club Key")),
    ConnectionData("RPD Basement", "Arms Storage", Has("Red Card Key")),
    ConnectionData("RPD Basement", "Sewage Disposal", Has("Manhole Opener")),
    ConnectionData("Sewage Disposal", "Ada Sewage Disposal"),
    ConnectionData("Sewage Disposal", "Sewers", HasAll("Bishop Plug", "Rook Plug", "Knight Plug", "King Plug")),
    ConnectionData("Sewers", "Sewers Water Pool Side", Has("Valve Handle")),
    ConnectionData("Sewers", "Factory", HasAll("Eagle Medal", "Wolf Medal")),
    ConnectionData("Factory", "Laboratory", Has("Down Key")),
    ConnectionData("Laboratory", "Sleeping Quarters B", Has("Flamethrower")),
    ConnectionData("Laboratory", "Laboratory B5", Has("Main Fuse")),
    ConnectionData("Laboratory B5", "Computer Room", Has("Umbrella Key Card")),
    ConnectionData("Laboratory", "Active Treatment Room", Has("Umbrella Key Card")),
    ConnectionData("Laboratory B5", "Cargo Room", Has("MO Disk")),
    ConnectionData("Cargo Room", "Gate Platform")
]

#EVENTS


def region_for_location(location_name: str, location_data: locations.LocationData) -> str:
    if location_name in LOCATION_REGION_OVERRIDES:
        return LOCATION_REGION_OVERRIDES[location_name]

    return ROOM_REGIONS[(location_data.stage, location_data.room)]


def create_and_connect_regions(world: RE2World) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: RE2World) -> None:
    menu = Region("Menu", world.player, world.multiworld)
    regions = [menu]

    unique_regions = dict.fromkeys(ROOM_REGIONS.values())
    for region_name in unique_regions:
        new_region = Region(region_name, world.player, world.multiworld)
        regions.append(new_region)

    world.multiworld.regions += regions

def connect_regions(world: RE2World) -> None:
    menu = world.get_region("Menu")
    city = world.get_region("City")

    menu.connect(city)

    for connection in CONNECTIONS:
        source = world.get_region(connection.source)
        target = world.get_region(connection.target)

        world.create_entrance(source, target, connection.rule)
