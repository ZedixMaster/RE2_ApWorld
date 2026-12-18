from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, Rule

if TYPE_CHECKING:
    from .world import RE2World


def set_all_rules(world: RE2World) -> None:
    world.set_completion_rule(Has("Victory"))