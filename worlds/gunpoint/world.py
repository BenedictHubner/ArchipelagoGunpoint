"""Implementation of the World class for the Gunpoint Archipelago."""

from worlds.AutoWorld import World

from . import web_world, items, locations, regions, rules


class GunpointWorld(World):
    """
    Gunpoint is a stealth puzzle game that lets you rewire its levels to trick people.
    You play a freelance spy who takes jobs from his clients to break into high security buildings and steal sensitive
    data.
    """

    game = "Gunpoint"
    web = web_world.GunpointWebWorld()
    origin_region_name = "Main Menu"

    item_name_to_id = items.ITEM_NAME_TO_ID
    location_name_to_id = locations.LOCATION_NAME_TO_ID

    def create_item(self, name: str) -> items.GunpointItem:
        """Creates an item for this world."""
        return items.create_single_item(self, name)

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_locations_and_events(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)
