from __future__ import annotations

from typing import NamedTuple, TYPE_CHECKING

from BaseClasses import ItemClassification, Location, LocationProgressType

from . import items, regions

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
    "City - Kendo Gun Shop: Back Door Shelves": LocationData(1001, 0, 0, 0x01, 8, 0x14, 15),
    "City - Kendo Gun Shop: Southeast Corner": LocationData(1000, 1, 0, 0x01, 9, 0x14, 15),
    "City - Kendo Gun Shop: Kendo's Body": LocationData(1002, 15, 0, 0x01, 11, 0x07, 4, 0xDE0),

    "City - Basketball Yard: Back of Van": LocationData(1003, 154, 0, 0x02, 7, 0x14, 15),

    "City - Back Alley: Trash Cans": LocationData(1004, 161, 0, 0x18, 4, 0x14, 15),

    "City - Bus: Back Seat": LocationData(1005, 195, 0, 0x1A, 2, 0x14, 15),

    "City - R.P.D. Courtyard: Northeast Shrub": LocationData(1006, 211, 0, 0x03, 5, 0x26, 1),

    "R.P.D. 1F - Main Hall: Next to Typewriter": LocationData(1007, 166, 1, 0x00, 4, 0x1E, 2),
    "R.P.D. 1F - Main Hall: Across from Typewriter": LocationData(1008, 152, 1, 0x00, 19, 0x14, 30),

    "R.P.D. 1F - West Office: Small Office Desk": LocationData(1009, 113, 1, 0x02, 7, 0x5B, 1),
    "R.P.D. 1F - West Office: North West Corner": LocationData(1010, 114, 1, 0x02, 18, 0x26, 1),
    "R.P.D. 1F - West Office: South Lockers": LocationData(1011, 115, 1, 0x02, 12, 0x14, 15),

    "R.P.D. 1F - 'L' Corridor: Officer Body": LocationData(1012, 3, 1, 0x04, 4, 0x14, 15),
    "R.P.D. 1F - 'L' Corridor: Next to Door": LocationData(1013, 46, 1, 0x04, 5, 0x26, 1),

    "R.P.D. 1F - Operations Room: Back Room North West Corner": LocationData(1014, 28, 1, 0x06, 5, 0x14, 15),
    "R.P.D. 1F - Operations Room: Fireplace": LocationData(1015, 31, 1, 0x06, 3, 0x33, 1),

    "R.P.D. 1F - West Stairway: Underneath Stairs Right": LocationData(1016, 148, 1, 0x07, 5, 0x26, 1),
    "R.P.D. 1F - West Stairway: Underneath Stairs Left": LocationData(1017, 167, 1, 0x07, 6, 0x26, 1),

    "R.P.D. 1F - Dark Room: Next to Typewriter": LocationData(1018, 141, 1, 0x08, 31, 0x1E, 2),
    "R.P.D. 1F - Dark Room: Drawers": LocationData(1019, 216, 1, 0x08, 13, 0x14, 15),

    "R.P.D. 2F - West Stairway: Statue Puzzle": LocationData(1020, 32, 0, 0x0C, 5, 0x33, 1),
    "R.P.D. 2F - West Stairway: Behind Statue": LocationData(1021, 210, 0, 0x0C, 12, 0x14, 15),

    "R.P.D. 2F - S.T.A.R.S. Office: Underneath Chris's Diary": LocationData(1022, 104, 0, 0x15, 2, 0x47, 1),
    "R.P.D. 2F - S.T.A.R.S. Office: Weapons Locker": LocationData(1023, 103, 0, 0x15, 13, 0x07, 5),
    "R.P.D. 2F - S.T.A.R.S. Office: Med Pack": LocationData(1024, 40, 0, 0x15, 16, 0x23, 1),
    "R.P.D. 2F - S.T.A.R.S. Office: Behind Wesker's Desk": LocationData(1025, 101, 0, 0x15, 9, 0x14, 15),

    "R.P.D. 1F - Main Hall: Statue Urn Puzzle": LocationData(1026, 93, 1, 0x00, 9, 0x59, 1),

    "R.P.D. 2F - Lounge: Locker": LocationData(1027, 145, 0, 0x13, 5, 0x14, 15),

    "R.P.D. 2F - Library: South Table": LocationData(1028, 22, 0, 0x12, 12, 0x27, 1),
    "R.P.D. 2F - Library: Bookshelf Puzzle": LocationData(1029, 21, 0, 0x12, 11, 0x3B, 1),

    "R.P.D. 2F - Waiting Room: Sofa": LocationData(1030, 38, 0, 0x0F, 5, 0x1F, 1),
    "R.P.D. 2F - Waiting Room: Next to Typewriter": LocationData(1031, 139, 0, 0x0F, 3, 0x1E, 2),

    "R.P.D. 2F - East Hallway: Officer Body": LocationData(1032, 13, 0, 0x09, 3, 0x14, 15),

    "City - Outside Shed: Table by Typewriter 1": LocationData(1033, 7, 0, 0x06, 2, 0x1E, 2),
    "City - Outside Shed: Table by Typewriter 2": LocationData(1034, 9, 0, 0x06, 3, 0x14, 15),
    "City - Outside Shed: Floor By Table": LocationData(1035, 8, 0, 0x06, 4, 0x32, 1),

    "R.P.D. 2F - Helipad: Helicopter": LocationData(1036, 213, 0, 0x08, 5, 0x14, 15),

    "R.P.D. - Emergency Stairway: Balcony Herb": LocationData(1037, 58, 0, 0x16, 3, 0x26, 1),
    "R.P.D. - Emergency Stairway: Ground Floor Right Herb": LocationData(1038, 57, 0, 0x16, 2, 0x26, 1),
    "R.P.D. - Emergency Stairway: Ground Floor Left Herb": LocationData(1039, 59, 0, 0x16, 4, 0x26, 1),

    "R.P.D. 1F - East Office: Officer Body": LocationData(1040, 74, 1, 0x0B, 4, 0x14, 15),
    "R.P.D. 1F - East Office: Table Next to Small Office": LocationData(1041, 84, 1, 0x0B, 5, 0x1E, 2),
    "R.P.D. 1F - East Office: Office Safe Shotgun Shells": LocationData(1042, 78, 1, 0x0B, 10, 0x15, 7),
    "R.P.D. 1F - East Office: Behind Office Desk 1": LocationData(1043, 217, 1, 0x0B, 28, 0x26, 1),
    "R.P.D. 1F - East Office: Behind Office Desk 2": LocationData(1044, 81, 1, 0x0B, 29, 0x26, 1),

    "R.P.D. 1F - East Hallway: Near Vending Machines": LocationData(1045, 33, 1, 0x0A, 8, 0x26, 1),

    "R.P.D. 1F - Interrogation Corridor: Near Press Room": LocationData(1046, 170, 1, 0x0C, 5, 0x27, 1),

    "R.P.D. 1F - Observation Room: On the Table": LocationData(1047, 60, 1, 0x0E, 4, 0x1F, 1),

    "R.P.D. 1F - Waiting Room: Small Key Desk": LocationData(1048, 92, 1, 0x01, 9, 0x14, 15),

    "R.P.D. 2F - Lounge: Small Key Desk": LocationData(1049, 18, 0, 0x13, 4, 0x20, 1),

    "R.P.D. 2F - Storage Room: Wooden Box": LocationData(1050, 97, 0, 0x0B, 2, 0x5A, 2),
    "R.P.D. 2F - Storage Room: Northwest Corner": LocationData(1051, 99, 0, 0x0B, 3, 0x15, 7),
    "R.P.D. 2F - Storage Room: Giant Vase": LocationData(1052, 220, 0, 0x0B, 5, 0x1E, 2),
    "R.P.D. 2F - Storage Room: Statue Jewel Puzzle": LocationData(1053, 95, 0, 0x0B, 16, 0x3E, 1),

    "R.P.D. 1F - File Storage: Entrance Cabinet": LocationData(1054, 35, 1, 0x03, 2, 0x1E, 2),
    "R.P.D. 1F - File Storage: Rear Cabinet": LocationData(1055, 34, 1, 0x03, 1, 0x14, 15),
    "R.P.D. 1F - File Storage: Top of Rear Cabinet": LocationData(1056, 188, 1, 0x03, 5, 0x43, 1),

    "R.P.D. 1F - Evidence Room: Lockers Near Door": LocationData(1057, 71, 1, 0x09, 3, 0x15, 7),
    "R.P.D. 1F - Evidence Room: Back Right Lockers": LocationData(1058, 69, 1, 0x09, 2, 0x44, 1),

    "R.P.D. 1F - Interrogation Room: On the Table 1": LocationData(1059, 199, 1, 0x0E, 8, 0x56, 1),
    "R.P.D. 1F - Interrogation Room: On the Table 2": LocationData(1060, 110, 1, 0x0E, 6, 0x23, 1),
    "R.P.D. 1F - Interrogation Room: South Shelf": LocationData(1061, 56, 1, 0x0E, 3, 0x3C, 1),

    "R.P.D. 1F - Watchman's Corridor: Floor Near Entrance 1": LocationData(1062, 218, 1, 0x0F, 6, 0x26, 1),
    "R.P.D. 1F - Watchman's Corridor: Floor Near Entrance 2": LocationData(1063, 27, 1, 0x0F, 5, 0x26, 1),
    "R.P.D. 1F - Watchman's Corridor: Floor Near Mop": LocationData(1064, 143, 1, 0x0F, 7, 0x15, 7),

    "R.P.D. B1 - Entrance Hallway: Crate Near East Exit": LocationData(1065, 221, 1, 0x11, 4, 0x14, 15),

    "R.P.D. B1 - Basement Area: Floor Near Entrance": LocationData(1066, 142, 1, 0x12, 31, 0x27, 2),

    "R.P.D. B1 - Generator Room: South West Corner": LocationData(1067, 253, 1, 0x13, 6, 0x26, 1),

    "R.P.D. B1 - Parking Garage: Near Exit Gate": LocationData(1068, 144, 1, 0x16, 27, 0x26, 1),

    "R.P.D. B1 - Cell Block Entrance: Table Next to Cell Gate": LocationData(1069, 117, 1, 0x19, 4, 0x14, 15),

    "R.P.D. B1 - Cells: First Cell Floor 1": LocationData(1070, 172, 2, 0x01, 7, 0x26, 1),
    "R.P.D. B1 - Cells: First Cell Floor 2": LocationData(1071, 136, 2, 0x01, 6, 0x28, 1),
    "R.P.D. B1 - Cells: Next to Ben's Cell": LocationData(1072, 118, 2, 0x01, 5, 0x4B, 1),

    "R.P.D. B1 - Kennel: Next to Third Kennel": LocationData(1073, 29, 1, 0x1A, 10, 0x27, 1),
    "R.P.D. B1 - Kennel: Inside First Kennel": LocationData(1074, 135, 1, 0x1A, 13, 0x28, 1),

    "Sewage Disposal - Storeroom West: Floor Near Item Box": LocationData(1075, 134, 2, 0x0C, 3, 0x28, 1),
    "Sewage Disposal - Storeroom West: Next to Typewriter": LocationData(1076, 140, 2, 0x0C, 1, 0x1E, 2),

    "Sewage Disposal - Construction Storage: Floor next to Elevator": LocationData(1077, 194, 2, 0x07, 3, 0x15, 7),

    "Sewage Disposal - Cesspool Entrance: After Ada 1": LocationData(1078, 124, 2, 0x0B, 4, 0x5C, 3),

    "R.P.D. 1F - Watchman's Room: On Table": LocationData(1079, 219, 1, 0x10, 4, 0x1E, 2),
    "R.P.D. 1F - Watchman's Room: On Nightstand": LocationData(1080, 85, 1, 0x10, 2, 0x05, 8),
    "R.P.D. 1F - Watchman's Room: Inside Lockers": LocationData(1081, 87, 1, 0x10, 3, 0x15, 7),

    "R.P.D. 1F - Press Room: Back Table": LocationData(1082, 109, 1, 0x0D, 2, 0x45, 1),
    "R.P.D. 1F - Press Room: Floor Near Desk": LocationData(1083, 215, 1, 0x0D, 11, 0x23, 1),
    "R.P.D. 1F - Press Room: Furnace Puzzle": LocationData(1084, 108, 1, 0x0D, 1, 0x4A, 1),

    "R.P.D. B1 - Arms Storage: Weapons Locker MAC11 Submachine Gun": LocationData(1085, 62, 1, 0x14, 6, 0x0F, 100),
    "R.P.D. B1 - Arms Storage: East Bench 2": LocationData(1086, 65, 1, 0x14, 2, 0x14, 15),
    "R.P.D. B1 - Arms Storage: East Bench 1": LocationData(1087, 64, 1, 0x14, 1, 0x14, 15),
    "R.P.D. B1 - Arms Storage: East Bench 3": LocationData(1088, 68, 1, 0x14, 5, 0x15, 7),

    "R.P.D. B1 - Autopsy Room: Farside Cabinets": LocationData(1089, 50, 1, 0x15, 3, 0x34, 1),

    "R.P.D. 3F - Cog Room: Cog & Crank Puzzle": LocationData(1090, 55, 0, 0x11, 2, 0x3D, 1),

    "Sewer B1 - Sewer North Passage: Near Walkway Door 1": LocationData(1091, 164, 3, 0x02, 3, 0x28, 1),
    "Sewer B1 - Sewer North Passage: Near Walkway Door 2": LocationData(1092, 165, 3, 0x02, 4, 0x28, 1),

    "Sewer B1 - Control Room 2: Northwest Cupboard": LocationData(1093, 173, 3, 0x03, 16, 0x14, 30),
    "Sewer B1 - Control Room 2: Cabinet Near Elevator": LocationData(1094, 52, 3, 0x03, 14, 0x23, 1),
    "Sewer B1 - Control Room 2: Next To Typewriter": LocationData(1095, 51, 3, 0x03, 3, 0x1E, 2),
    "Sewer B2 - Warehouse 2: Back Shelves": LocationData(1096, 175, 3, 0x03, 19, 0x15, 7),
    "Sewer B2 - Warehouse 2: Front Shelves": LocationData(1097, 176, 3, 0x03, 20, 0x16, 8),

    "Sewer B2 - Sewer Passage 1: Alcove Bodies 1": LocationData(1098, 190, 3, 0x05, 6, 0x49, 1),
    "Sewer B2 - Sewer Passage 1: Alcove Bodies 2": LocationData(1099, 191, 3, 0x05, 7, 0x15, 7),

    "Sewer B2 - Water Pool: Floor After Bridge 2": LocationData(1100, 150, 3, 0x08, 8, 0x26, 1),
    "Sewer B2 - Water Pool: Floor After Bridge 1": LocationData(1101, 149, 3, 0x08, 7, 0x26, 1),
    "Sewer B2 - Water Pool: Next To Typewriter 1": LocationData(1102, 214, 3, 0x08, 2, 0x1E, 2),
    "Sewer B2 - Water Pool: Next To Typewriter 2": LocationData(1103, 185, 3, 0x08, 9, 0x15, 7),

    "Sewer B2 - Dumping Area: Inside East Trash Pile": LocationData(1104, 181, 3, 0x10, 7, 0x1E, 2),

    "Sewer B1 - Upper Walkway: Officer Body": LocationData(1105, 184, 3, 0x09, 11, 0x48, 1),

    "Factory - Cable Car Platform: Ground Near Flare Gun": LocationData(1106, 18, 4, 0x01, 2, 0x3F, 1),

    "Factory - Tunnel 1: Corner Corpse": LocationData(1107, 21, 4, 0x02, 4, 0x22, 1),

    "Factory - Tunnel 2: East Branch 2": LocationData(1108, 65, 4, 0x08, 3, 0x26, 1),
    "Factory - Tunnel 2: East Branch 1": LocationData(1109, 64, 4, 0x08, 2, 0x26, 1),

    "Factory - Turntable Control Room: Next To Typewriter": LocationData(1110, 80, 4, 0x03, 3, 0x1E, 2),
    "Factory - Turntable Control Room: Wall Cabinet": LocationData(1111, 26, 4, 0x03, 15, 0x23, 1),
    "Factory - Turntable Control Room: Near Control Panel 1": LocationData(1112, 2, 4, 0x03, 5, 0x16, 8),
    "Factory - Turntable Control Room: Near Control Panel 2": LocationData(1113, 3, 4, 0x03, 4, 0x15, 7),

    "Factory - Turntable Yard: Inside Oil Drum": LocationData(1114, 68, 4, 0x04, 2, 0x14, 15),

    "Lab - Security Room: Computer Desk": LocationData(1115, 54, 5, 0x07, 6, 0x16, 8),
    "Lab - Security Room: Lockers": LocationData(1116, 53, 5, 0x07, 5, 0x15, 7),
    "Lab - Security Room: Next To Typewriter": LocationData(1117, 27, 5, 0x07, 3, 0x1E, 2),
    "Lab - Security Room: On Top of Fridge": LocationData(1118, 52, 5, 0x07, 4, 0x26, 1),

    "Factory - Turntable Cabin: Hook in Cockpit": LocationData(1119, 23, 4, 0x05, 5, 0x5D, 1),
    "Factory - Turntable Cabin: Toilet Cubicle": LocationData(1120, 11, 4, 0x05, 7, 0x16, 8),

    "Lab - Sleeping Quarters A: Lockers": LocationData(1121, 51, 5, 0x0A, 13, 0x10, 100),

    "Lab - Sleeping Quarters B: Lockers 1": LocationData(1122, 37, 5, 0x09, 8, 0x15, 7),
    "Lab - Sleeping Quarters B: Lockers 2": LocationData(1123, 38, 5, 0x09, 9, 0x15, 7),
    "Lab - Sleeping Quarters B: Near Door": LocationData(1124, 6, 5, 0x09, 7, 0x1E, 2),

    "Lab - Cold Room: On Small Shelf": LocationData(1125, 61, 5, 0x0D, 2, 0x4D, 1),
    "Lab - Cold Room: On Oil Drum": LocationData(1126, 69, 5, 0x0D, 3, 0x23, 1),
    "Lab - Cold Room: Fuse Case Puzzle": LocationData(1127, 24, 5, 0x0D, 1, 0x4C, 1),

    "Lab - Level 4 Walkway: Catwalk 1": LocationData(1128, 0, 5, 0x0E, 4, 0x26, 1),
    "Lab - Level 4 Walkway: Catwalk 2": LocationData(1129, 1, 5, 0x0E, 5, 0x26, 1),

    "Lab - Central Corridor: Back Wall 3": LocationData(1130, 81, 5, 0x16, 6, 0x26, 1),
    "Lab - Central Corridor: Back Wall 2": LocationData(1131, 75, 5, 0x16, 5, 0x26, 1),
    "Lab - Central Corridor: Back Wall 1": LocationData(1132, 74, 5, 0x16, 4, 0x26, 1),

    "Lab - Lab Entry Corridor: Southwest Corner": LocationData(1133, 56, 5, 0x14, 5, 0x27, 1),

    "Lab - P-4 Laboratory: Weapons Locker": LocationData(1134, 41, 5, 0x15, 7, 0x21, 1),
    "Lab - P-4 Laboratory: East Bench": LocationData(1135, 43, 5, 0x15, 5, 0x61, 2),
    "Lab - P-4 Laboratory: End of Long Desk": LocationData(1136, 82, 5, 0x15, 20, 0x1E, 2),

    "Lab - Active Treatment Experimentation Room: Gurney 1": LocationData(1137, 12, 5, 0x10, 7, 0x23, 1),
    "Lab - Active Treatment Experimentation Room: Gurney 2": LocationData(1138, 45, 5, 0x10, 3, 0x16, 8),
    "Lab - Active Treatment Experimentation Room: Operating Table": LocationData(1139, 14, 5, 0x10, 6, 0x60, 1),
}


LOCATION_NAME_TO_ID = { name: data.ap_id for name, data in LOCATION_TABLE.items() }


EXCLUDED_LOCATIONS = {
    "Sewage Disposal - Construction Storage: Floor next to Elevator"
}


class RE2Location(Location):
    game = "Resident Evil 2"


def create_all_locations(world: RE2World) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: RE2World) -> None:
    locations_by_region: dict[str, dict[str, int]] = {}

    for name, data in LOCATION_TABLE.items():
        region = regions.region_for_location(name, data)

        region_data = locations_by_region.setdefault(region, {})
        region_data[name] = data.ap_id

    for region_name, region_locations in locations_by_region.items():
        world_region = world.get_region(region_name)
        world_region.add_locations(region_locations, RE2Location)

    for location_name in EXCLUDED_LOCATIONS:
        world.get_location(location_name).progress_type = LocationProgressType.EXCLUDED


def create_events(world: RE2World) -> None:
    gate_platform = world.get_region("Gate Platform")
    gate_platform.add_event("Leon A Ending", "Victory", location_type=RE2Location, item_type=items.RE2Item)


def locations_in_room(stage: int, room: int) -> list[LocationData]:
    location_list: list[LocationData] = []
    for location in LOCATION_TABLE.values():
        if location.stage == stage and location.room == room:
            location_list.append(location)

    return location_list
