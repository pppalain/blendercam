import os
from pathlib import Path

import bpy
import bpy.utils.previews

from ..t3dn_bip import previews

collection = previews.new(max_size=(2048, 2048))

preview_collections = {}


def register():
    icon_images = [
        # Cutter Icons
        "CutterIcon_End",
        "CutterIcon_Ballnose",
        "CutterIcon_VCarve",
        "CutterIcon_CylinderCone",
        "CutterIcon_LaserPlasma",
        "CutterIcon_Bullnose",
        "CutterIcon_Ballcone",
        # Fabex Logo
        "FabexCNC_Logo",
        # Strategy Icons
        "StrategyIcon_Waterline",
        "StrategyIcon_Pocket",
        "StrategyIcon_Cutout",
        "StrategyIcon_Cross",
        "StrategyIcon_Block",
        "StrategyIcon_Parallel",
        "StrategyIcon_Circles",
        "StrategyIcon_Spiral",
    ]

    fabex_icons = bpy.utils.previews.new()
    icons_dir = Path(__file__).parent
    for image in icon_images:
        fabex_icons.load(image, os.path.join(icons_dir, f"{image}.png"), "IMAGE")
    preview_collections["FABEX"] = fabex_icons


def unregister():
    for fabex_icons in preview_collections.values():
        bpy.utils.previews.remove(fabex_icons)
    preview_collections.clear()
