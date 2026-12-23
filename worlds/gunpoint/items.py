"""Multiworld item definitions for Gunpoint."""

from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import GunpointWorld

ITEM_NAME_TO_ID = {
    "Level Unlock - Rooke: Guarded": 1,
    "Level Unlock - Rooke: Crossed Wires": 2,
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Level Unlock - Rooke: Guarded": ItemClassification.progression,
    "Level Unlock - Rooke: Crossed Wires": ItemClassification.progression,
}


class GunpointItem(Item):
    game = "Gunpoint"


def create_single_item(world: GunpointWorld, name: str) -> GunpointItem:
    return GunpointItem(name, DEFAULT_ITEM_CLASSIFICATIONS[name], ITEM_NAME_TO_ID[name], world.player)


def create_all_items(world):
    itempool: list[Item] = [
        world.create_item("Level Unlock - Rooke: Guarded"),
        world.create_item("Level Unlock - Rooke: Crossed Wires"),
    ]

    # TODO: Can't actually do this. Need to be able to create filler items.
    assert len(itempool) == len(world.multiworld.get_unfilled_locations(world.player))

    world.multiworld.itempool += itempool
