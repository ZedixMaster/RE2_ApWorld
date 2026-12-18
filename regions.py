from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from .world import RE2World

def create_and_connect_regions(world: RE2World) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: RE2World) -> None:
    menu = Region("Menu", world.player, world.multiworld)
    city = Region("City", world.player, world.multiworld)

    regions = [menu, city]

    world.multiworld.regions += regions

def connect_regions(world: RE2World) -> None:
    menu = world.get_region("Menu")
    city = world.get_region("City")

    menu.connect(city)