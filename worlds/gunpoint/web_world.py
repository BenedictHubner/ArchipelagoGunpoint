"""Implements the WebWorld class for Gunpoint, used to display the game on the Archipelago website."""

from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld


class GunpointWebWorld(WebWorld):
    """
    Implements the WebWorld class for Gunpoint, used to display the game on the Archipelago website.
    """

    game = "Gunpoint"
    theme = "grassFlowers"

    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the Gunpoint Archipelago world.",
        "English",
        "en_Setup.md",
        "",  # `link` param - unused
        ["Sir_Ben_of_Eye"],
    )
    tutorials = [setup_en]

    # TODO: Add options once implemented.
