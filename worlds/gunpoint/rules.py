"""Logic/access rules for the Gunpoint multiworld."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import Has

if TYPE_CHECKING:
    from .world import GunpointWorld


def set_all_rules(world: GunpointWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: GunpointWorld) -> None:
    # Already handled when creating regions, but may be expanded later 
    pass


def set_all_location_rules(world: GunpointWorld) -> None:
    # Only access rules for current locations is region access
    pass


def set_completion_condition(world: GunpointWorld) -> None:
    world.set_completion_rule(Has("Victory"))
