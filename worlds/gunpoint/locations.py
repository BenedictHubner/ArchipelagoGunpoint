"""Multiworld location definitions for Gunpoint."""

from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location

from .items import GunpointItem

if TYPE_CHECKING:
    from .world import GunpointWorld

LOCATION_NAME_TO_ID = {
    "Level Clear - Rooke: Caught on Camera": 1,
    "Level Clear - Rooke: Guarded": 2,
}


def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


class GunpointLocation(Location):
    game: str = "Gunpoint"


def create_locations(world: GunpointWorld) -> None:
    level_rooke_coc = world.get_region("Level - Rooke: Caught on Camera")
    level_rooke_g = world.get_region("Level - Rooke: Guarded")

    level_rooke_coc.add_locations(
        get_location_names_with_ids(["Level Clear - Rooke: Caught on Camera"]), GunpointLocation
    )
    level_rooke_g.add_locations(get_location_names_with_ids(["Level Clear - Rooke: Guarded"]), GunpointLocation)


def create_events(world: GunpointWorld) -> None:
    level_rooke_cw = world.get_region("Level - Rooke: Crossed Wires")
    level_rooke_cw.add_event(
        "Level Clear - Rooke: Crossed Wires", "Victory", location_type=GunpointLocation, item_type=GunpointItem
    )


def create_locations_and_events(world: GunpointWorld) -> None:
    create_locations(world)
    create_events(world)
