"""Extra components for the Gunpoint Archipelago implementation."""

from worlds.LauncherComponents import Component, Type, components, launch


def run_client(*args: str) -> None:
    # Lazy import to only import when actually needed.
    from .client import launch_gunpoint_client

    launch(launch_gunpoint_client, name="GunpointClient", args=args)


components.append(
    Component(
        display_name="Gunpoint Client",
        icon="icon",
        component_type=Type.CLIENT,
        func=run_client,
        game_name="Gunpoint",
        supports_uri=True,
        description="Connect a running Gunpoint instance to a multiworld.",
    )
)
