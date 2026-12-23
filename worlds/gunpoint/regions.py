"""Multiworld region definitions for Gunpoint."""

from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from .world import GunpointWorld


def create_and_connect_regions(world: GunpointWorld) -> None:
    regions = [
        Region("Main Menu", world.player, world.multiworld),
        Region("Level - Rooke: Caught on Camera", world.player, world.multiworld),
        Region("Level - Rooke: Guarded", world.player, world.multiworld),
        Region("Level - Rooke: Crossed Wires", world.player, world.multiworld),
    ]

    world.multiworld.regions.extend(regions)
    _connect_regions(world)


def _connect_regions(world: GunpointWorld) -> None:
    main_menu = world.get_region("Main Menu")
    level_rooke_coc = world.get_region("Level - Rooke: Caught on Camera")
    level_rooke_g = world.get_region("Level - Rooke: Guarded")
    level_rooke_cw = world.get_region("Level - Rooke: Crossed Wires")

    main_menu.connect(level_rooke_coc, "Rooke: Caught on Camera")
    main_menu.connect(
        level_rooke_g, "Rooke: Guarded", lambda state: state.has("Level Unlock - Rooke: Guarded", world.player)
    )
    main_menu.connect(
        level_rooke_cw,
        "Rooke: Crossed Wires",
        lambda state: state.has("Level Unlock - Rooke: Crossed Wires", world.player),
    )
