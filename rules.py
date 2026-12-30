from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

if TYPE_CHECKING:
    from .world import RE2World


LOCATION_RULES = {
    "R.P.D. 1F - Main Hall: Statue Urn Puzzle": Has("Unicorn Medal"),
    "R.P.D. 2F - Storage Room: Statue Jewel Puzzle": Has("Red Jewel", 2),
    "R.P.D. 3F - Cog Room: Cog & Crank Puzzle": HasAll("Cog", "Crank"),
    "R.P.D. 1F - Waiting Room: Small Key Desk": Has("Small Key", 2),
    "R.P.D. 2F - Lounge: Small Key Desk": Has("Small Key", 2),
    "Lab - Cold Room: Fuse Case Puzzle": Has("Fuse Case"),
    "Lab - P-4 Laboratory: Weapons Locker": Has("Weapon Storage Key")
}


def set_all_rules(world: RE2World) -> None:
    for location_name, rule in LOCATION_RULES.items():
        world.set_rule(world.get_location(location_name), rule)

    world.set_completion_rule(Has("Victory"))
