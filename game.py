"""
#Bears and Berries is a casual berry-collecting game. 
#The player controls a bear that moves around the playfield to pick up berries before time runs out.
#Each level has a point target, and the player can earn coins to buy upgrades and accessories in the shop.
"""

# TABLE OF CONTENTS
# WINDOW AND SAVE FILE
# COLOR PALETTES
# BEAR CHARACTER COLORS
# FOX COLORS AND SETTINGS
# LEVEL TARGETS AND TIMES
# REGIONS AND ACHIEVEMENTS
# BERRY VALUES AND RARITY
# BERRY SPAWN SETTINGS
# BERRY MAGIC SETTINGS
# BEAR CHARACTER COLLECTION
# SHOP PRICES AND UNLOCKS
# SAVE DATA
# PLAYER PROFILES AND LEADERBOARD
# MUSIC AND SOUND
# BEAR, FOX AND BERRY SHAPES
# LEVEL SETUP AND SPAWNING
# RESULTS AND REWARDS
# SHOP AND AUDIO ACTIONS
# MOVEMENT, TIMER, AND PICKUPS
# SCENERY AND WEATHER
# MENUS, MAP, AND SCOREBOARD
# KEYBOARD AND MOUSE INPUT
# STARTUP

import asyncio
import copy
import json
import math
import random
from array import array
from pathlib import Path

import pygame
from js import document, window


# WINDOW AND SAVE FILE
# The game draws at this size, then scales the picture to fit the window.
WIDTH, HEIGHT = 800, 640
DISPLAY_MODES = ("Windowed", "Borderless", "Fullscreen")
WINDOW_SIZES = ((640, 512), (800, 640), (1000, 800), (1200, 960))
QUALITY_MODES = ("Low", "Medium", "High")
FPS_LIMITS = (30, 60, 120)
GAME_TITLE = "Bears and Berries"
FIELD = pygame.Rect(18, 110, 764, 512)
SAVE_PATH = Path("bear_save.json")
STORAGE_KEY = "bear-and-berries.profiles.v1"
# COLOR PALETTES
# Edit the hex strings here to recolor the game. The Brown Coat tuple is fur, outline, then muzzle.
UI_COLORS = {
    "Ink": "#232c28",
    "Cream": "#fff4d5",
    "Gold": "#ffcf68",
    "Background": "#1b2422",
    "Button": "#3d5648",
    "Button Hover": "#637c5b",
    "Disabled Button": "#39413f",
    "Disabled Text": "#c0c8be",
    "Panel": "#2c3a33",
    "Warning": "#ff8778",
    "Progress Track": "#4d574e",
}

BEAR_COLORS = {
    "Brown Coat": ("#aa6f44", "#5d3629", "#f0c28b"),
    "Shadow": "#363238",
    "Red Scarf": "#bb2f3a",
    "Explorer Hat": ("#67512c", "#806234"),
}

# BEAR CHARACTER COLORS
# Each tuple contains the fur, outline, and muzzle colors.
CHARACTER_COLORS = {
    "Brown Bear": ("#aa6f44", "#5d3629", "#f0c28b"),
    "Black Bear": ("#353638", "#242426", "#bfa58a"),
    "Polar Bear": ("#f1f0e7", "#bdc8cd", "#ffffff"),
    "Panda": ("#f0eee8", "#303033", "#ffffff"),
    "Spirit Bear": ("#a998d4", "#73619d", "#ded2f4"),
    "Golden Bear": ("#dfa949", "#aa7734", "#ffe1a0"),
}

# FOX COLORS AND SETTINGS
FOX_COLORS = {
    "Fur": "#e5833c", "Outline": "#713c2b", "Cream": "#fff0d4",
    "Ear": "#a34e3d", "Paw": "#57362e", "Shadow": "#363238",
}
FOX_SPEED = 100
FOX_ESCAPE_SPEED = 155
FOX_ESCAPE_TIME = 0.9

BERRY_COLORS = {
    "Spoiled Berry": "#594648",
    "Gooseberry": "#6da834",
    "Blueberry": "#4163c1",
    "Golden Berry": "#f8c33a",
    "Cloudberry": "#f18235",
    "Blackberry": "#8240a1",
    "Outline": "#312731",
    "Leaf": "#306f3a",
}

REGION_COLORS = {
    "The Green Woodlands": ("#96bd79", "#346e43"),
    "The Autumn Valley": ("#c69252", "#95482b"),
    "The Frozen Mountains": ("#bbd9e4", "#417085"),
    "The Magical Forest": ("#856ca4", "#4f3972"),
    "The Celestial Wilderness": ("#34426e", "#202b4c"),
}

SCENERY_COLORS = {
    "Snow Patch": "#def0f5",
    "Mushroom": "#ed9ad1",
    "Ground Sparkle": "#667fae",
    "Tree Trunk": "#6a4635",
    "Rain": "#abd3e2",
    "Falling Leaf": "#e6aa4a",
    "Snowflake": "#fafeff",
    "Starlight": "#c0d9ff",
    "Aurora": ("#487898", "#507898", "#587898"),
}

INK = UI_COLORS["Ink"]
CREAM = UI_COLORS["Cream"]
GOLD = UI_COLORS["Gold"]

# LEVEL TARGETS AND TIMES
# Rows are in play order. Extra Time is applied when a level starts.
# Each row contains the level name, point target and base time in seconds.
LEVELS = [
    ('Sunny Meadow', 500, 60),
    ('Birch Woodland', 600, 60),
    ('Pine Forest', 700, 58),
    ('Willow Creek', 800, 58),
    ('Clover Fields', 900, 56),
    ('Honeybrook', 1000, 56),
    ('Fern Valley', 1100, 54),
    ('Oakwood Trail', 1200, 54),
    ('Wildflower Grove', 1300, 52),
    ('Ancient Oak Sanctuary', 1400, 60),
    ('Maple Grove', 1500, 60),
    ('Golden Valley', 1650, 60),
    ('Pumpkin Hollow', 1750, 58),
    ('Amber Forest', 1900, 58),
    ('Harvest Hills', 2050, 56),
    ('Cinnamon Woods', 2150, 56),
    ('Acorn Alley', 2300, 54),
    ('Crimson Creek', 2450, 54),
    ('Maple Mountain', 2550, 52),
    ('Autumn Sanctuary', 2700, 60),
    ('Snowflake Woods', 2800, 60),
    ('Frozen Creek', 2950, 60),
    ('Frostbite Mountain', 3100, 58),
    ('Crystal Cavern', 3250, 58),
    ('Snowdrift Valley', 3400, 56),
    ('Icicle Forest', 3600, 56),
    ('Glacier Lake', 3750, 54),
    ('Blizzard Pass', 3900, 54),
    ('Frozen Summit', 4050, 52),
    ('Winter Sanctuary', 4200, 60),
    ('Enchanted Woods', 4300, 60),
    ('Mushroom Kingdom', 4500, 60),
    ('Fairy Grove', 4700, 58),
    ('Mystic Forest', 4850, 58),
    ('Wishing Woods', 5050, 56),
    ('Moonflower Garden', 5250, 56),
    ('Spellbound Creek', 5450, 54),
    ('Pixie Hollow', 5600, 54),
    ('Ancient Rune Forest', 5800, 52),
    ('Enchanted Sanctuary', 6000, 60),
    ('Moonlight Meadow', 6100, 60),
    ('Starlight Lake', 6300, 60),
    ('Aurora Valley', 6500, 58),
    ('Comet Creek', 6750, 58),
    ('Twilight Grove', 6950, 56),
    ('Nebula Forest', 7150, 56),
    ('Silver Moon Hills', 7350, 54),
    ('Midnight Garden', 7600, 54),
    ('Starfall Summit', 7800, 52),
    ('Celestial Sanctuary', 8000, 60),
    ('Emerald Jungle', 8200, 70),
    ('Bamboo Grove', 8450, 70),
    ('Vinewood Trail', 8650, 68),
    ('Tropical Creek', 8900, 68),
    ('Hidden Lagoon', 9100, 66),
    ('Ancient Ruins', 9350, 66),
    ('Wild Canopy', 9550, 64),
    ('Venom Valley', 9800, 64),
    ('Lost Temple', 10000, 62),
    ('Jungle Sanctuary', 10250, 70),
    ('Rainfall Meadow', 10500, 70),
    ('Mistwood', 10750, 70),
    ('Stormy Creek', 11000, 68),
    ('Thunder Hills', 11250, 68),
    ('Windfall Forest', 11500, 66),
    ('Lightning Grove', 11750, 66),
    ('Flooded Valley', 12000, 64),
    ('Tempest Trail', 12250, 64),
    ('Thunder Peak', 12500, 62),
    ('Storm Sanctuary', 12750, 70),
    ('Ember Woods', 13000, 70),
    ('Ashen Meadow', 13300, 70),
    ('Smoldering Creek', 13550, 68),
    ('Obsidian Grove', 13850, 68),
    ('Cinder Valley', 14100, 66),
    ('Magma Caverns', 14400, 66),
    ('Burning Ridge', 14650, 64),
    ('Molten Forest', 14950, 64),
    ('Volcanic Summit', 15200, 62),
    ('Ember Sanctuary', 15500, 70),
    ('Quartz Meadow', 15750, 70),
    ('Sapphire Grove', 16050, 70),
    ('Amethyst Woods', 16350, 68),
    ('Emerald Cavern', 16650, 68),
    ('Ruby Creek', 16950, 66),
    ('Diamond Valley', 17300, 66),
    ('Prismatic Forest', 17600, 64),
    ('Opal Mountain', 17900, 64),
    ('Crystal Palace', 18200, 62),
    ('Crystal Sanctuary', 18500, 70),
    ('Golden Woodland', 19000, 70),
    ('Ancient Meadow', 19550, 70),
    ('Eternal Forest', 20100, 68),
    ('Phantom Grove', 20650, 68),
    ('Dragonberry Valley', 21200, 66),
    ('Royal Garden', 21800, 66),
    ('Mythical Mountains', 22350, 64),
    ('Eternal Twilight', 22900, 64),
    ('The Forgotten Kingdom', 23450, 62),
    ('Legendary Berry Sanctuary', 24000, 70),
]

# Old level IDs map to their named or renamed equivalent within the same region.
LEGACY_LEVEL_MAP = {1: 1, 2: 2, 3: 3, 4: 4, 5: 11, 6: 12, 7: 13, 8: 14, 9: 21, 10: 22, 11: 23, 12: 24, 13: 31, 14: 32, 15: 33, 16: 34, 17: 41, 18: 42, 19: 43, 20: 50, 21: 53, 22: 51, 23: 55, 24: 52, 25: 57, 26: 59, 27: 61, 28: 63, 29: 65, 30: 64, 31: 66, 32: 68, 33: 71, 34: 72, 35: 76, 36: 75, 37: 74, 38: 79, 39: 81, 40: 85, 41: 87, 42: 82, 43: 86, 44: 89, 45: 92, 46: 91, 47: 96, 48: 93, 49: 98, 50: 100}
SAVE_VERSION = 2

# Keep early goals; compress later goals to match the slower berry supply.
LEVELS = [(name, target if target <= 1400 else
           1400 + round((target - 1400) / 4 / 25) * 25, seconds)
          for name, target, seconds in LEVELS]

# REGIONS AND ACHIEVEMENTS
# Each region covers ten levels. Achievements are awarded at each region end.
# Region name, ground color, tree color, and achievement.
REGIONS = [
    ("The Green Woodlands", *REGION_COLORS["The Green Woodlands"], "Woodland Explorer"),
    ("The Autumn Valley", *REGION_COLORS["The Autumn Valley"], "Autumn Adventurer"),
    ("The Frozen Mountains", *REGION_COLORS["The Frozen Mountains"], "Snow Bear"),
    ("The Magical Forest", *REGION_COLORS["The Magical Forest"], "Magical Forager"),
    ("The Celestial Wilderness", *REGION_COLORS["The Celestial Wilderness"], "Legendary Berry Master"),
    ("Forgotten Jungle", "#699654", "#254f39", "Jungle Explorer"),
    ("Thunderstorm Valley", "#758897", "#3d4f60", "Storm Survivor"),
    ("Volcanic Highlands", "#b17759", "#653b37", "Ember Champion"),
    ("Crystal Realm", "#85b9c5", "#446d87", "Crystal Collector"),
    ("Legendary Wilderness", "#b9a16b", "#655078", "Ultimate Berry Master"),
]

REGION_ENDS = list(range(10, 101, 10))

# REGIONAL FINALES: title, objective type, required amount, objective label.
# These are additional goals, not replacements for the normal score target.
FINALES = {
    10: ("Oak Harvest", "fresh", 18, "Fresh berries"),
    20: ("Autumn Feast", "rich", 8, "Gold, orange or purple berries"),
    30: ("Frozen Footsteps", "combo", 6, "Best combo"),
    40: ("Magic Awakening", "magic", 2, "Magic berries"),
    50: ("Starlight Search", "types", 4, "Different fresh berry types"),
    60: ("Fox's Rival", "fresh", 25, "Fresh berries"),
    70: ("Eye of the Storm", "time", 25, "Seconds survived"),
    80: ("Ember Escape", "combo", 8, "Best combo"),
    90: ("Crystal Collection", "rich", 12, "Gold, orange or purple berries"),
    100: ("Legendary Trial", "magic", 3, "Magic berries"),
}

def region_for(level):
    for index, end in enumerate(REGION_ENDS):
        if level <= end:
            return index
    return len(REGIONS) - 1

DIFFICULTIES = [
    ("Cozy", 1.5, .75, 5), ("Normal", 1, 1, 3),
    ("Hard", .8, 1.25, 2), ("Nightmare", .65, 1.5, 1),
]

# BERRY VALUES AND RARITY
# The last number is a relative weight. A larger weight makes that berry more common.
# Berry name, color, points, and relative spawn weight.
BERRIES = [
    ("Gooseberry", BERRY_COLORS["Gooseberry"], 10, 50),
    ("Blueberry", BERRY_COLORS["Blueberry"], 25, 28),
    ("Golden Berry", BERRY_COLORS["Golden Berry"], 50, 14),
    ("Cloudberry", BERRY_COLORS["Cloudberry"], 75, 6),
    ("Blackberry", BERRY_COLORS["Blackberry"], 100, 2),
    ("Spoiled Berry", BERRY_COLORS["Spoiled Berry"], -50, 0),
]
SPOILED_BERRY = len(BERRIES) - 1
FIRST_SPOILED_LEVEL = 6
SPOILED_SPAWN_WEIGHT = 8
# Cursed berry settings: minimum level, round chance, maximum active.
CURSED_RULES = [(71, .05, 1), (51, .15, 2), (21, .35, 4), (11, .60, 6)]
CURSED_BERRY_SPEED = 65
CURSED_BERRY_DETECTION = 180
CURSED_BERRY_WARNING = 1.5
CURSED_BERRY_MAX_SPEED = 120
CURSED_SPAWN_CHANCE = .45

# BERRY SPAWN SETTINGS
# Starting berries, seconds per new berry, maximum berries on the field.
SPAWN_SETTINGS = [
    (18, .75, 28), (20, .85, 30), (22, .90, 32),
    (24, .95, 34), (26, 1.00, 36), (28, 1.05, 38),
    (30, 1.10, 40), (32, 1.15, 42), (34, 1.20, 44),
    (36, 1.25, 46),
]
# Availability adjustments for Cozy, Normal, Hard and Nightmare.
SPAWN_DIFFICULTY = [1.15, 1.0, 0.9, 0.8]
CONTROL_MODES = ("Hybrid", "Keyboard", "Mouse")
# Choose how remaining time is displayed in timed game modes.
TIMER_DISPLAYS = ("Both", "Countdown", "Bar")
MAGNET_SPEED = 95
MIN_SPAWN_DISTANCE = 85
MAX_COMBO_MULTIPLIER = 2.0

# BERRY MAGIC SETTINGS
# Name, color, unlock level, effect duration, and guide description.
MAGIC_BERRIES = {
    "Clock": ("#65cbd4", 1, 0, "Adds five seconds to the timer."),
    "Heart": ("#e66b82", 3, 0, "Restores one heart, up to your starting maximum."),
    "Rainbow": ("#db91ec", 11, 10, "Doubles fresh berry points for 10 seconds."),
    "Frozen": ("#a8e9ff", 21, 5, "Freezes the fox, moving berries and timed hazards for 5 seconds."),
    "Magnet": ("#b69af0", 31, 5, "Attracts fresh berries for 5 seconds."),
    "Mystery": ("#e8c879", 41, 0, "Activates a randomly chosen available magic effect."),
}
MAGIC_SPAWN_RANGE = (18, 28)
MAGIC_LIFETIME = 12
MAGIC_MAGNET_RANGE = 175

# BEAR CHARACTER COLLECTION
# Character name, coin price, required level, coat colors, and special ability.
CHARACTERS = [
    ("Brown Bear", 0, 1, CHARACTER_COLORS["Brown Bear"],
     "Balanced stats"),
    ("Black Bear", 250, 5, CHARACTER_COLORS["Black Bear"],
     "10% faster movement"),
    ("Polar Bear", 450, 21, CHARACTER_COLORS["Polar Bear"],
     "No ice sliding"),
    ("Panda", 650, 31, CHARACTER_COLORS["Panda"],
     "One additional heart"),
    ("Spirit Bear", 1000, 41, CHARACTER_COLORS["Spirit Bear"],
     "40px extra magnet range"),
    ("Golden Bear", 1500, 61, CHARACTER_COLORS["Golden Bear"],
     "25% more Berry Coins"),
]

# SHOP PRICES AND UNLOCKS
# The required level must be unlocked before an item can be bought.
# Item name, coin price, required unlocked level, and shop description.
UPGRADES = [
    ("Berry Basket", 100, 1, "10% more berry points"),
    ("Large Basket", 250, 3, "25% more berry points"),
    ("Swift Paws", 200, 4, "20% faster movement"),
    ("Berry Magnet", 350, 6, "Attracts berries within 105 pixels"),
    ("Extra Time", 300, 8, "10 additional seconds"),
    ("Golden Basket", 600, 10, "50% more berry points"),
    ("Magical Paws", 750, 13, "40% faster movement"),
    ("Legendary Basket", 1500, 17, "Double berry points"),
    ("Heart Pendant", 400, 9, "One additional heart"),
    ("Snow Boots", 500, 9, "Prevent ice sliding"),
    ("Poison Shield", 750, 13, "Blocks one spoiled berry per round"),
    ("Explorer Lantern", 800, 17, "Larger light radius in dark woods"),
    ("Weather Cloak", 1000, 21, "Reduces wind and storm slowdown"),
    ("Mystic Magnet", 1250, 23, "Attracts berries within 185 pixels"),
    ("Celestial Basket", 2500, 27, "Triple berry points"),
    ("Master Paws", 3000, 30, "60% faster movement"),
    ("Magical Hourglass", 3500, 33, "20 additional seconds"),
    ("Guardian Charm", 5000, 39, "Blocks one damaging hazard per round"),
]
ACCESSORIES = [
    ("Red Scarf", 75, 1, "A warm scarf for the trail"),
    ("Explorer Hat", 150, 5, "A wide-brimmed woodland hat"),
    ("Golden Crown", 500, 12, "A crown for a berry champion"),
]

# Regional scarves unlock at each region finale.
REGION_SCARVES = ["Oak Scarf", "Autumn Scarf", "Frost Scarf", "Fairy Scarf", "Star Scarf",
                  "Jungle Scarf", "Storm Scarf", "Ember Scarf", "Crystal Scarf", "Royal Scarf"]
SCARF_COLORS = ["#557d36", "#e27d36", "#85d5f3", "#c78ee8", "#5268bf",
                "#18987a", "#788aab", "#ed5340", "#59c8cd", "#e7bb51"]
ACCESSORIES += [(name, 100 + 50 * i, (i + 1) * 10, "Regional collectible scarf")
                for i, name in enumerate(REGION_SCARVES)]


# SAVE DATA
# The save file sits beside this script. These are the starting values for a new game.
def new_save():
    return {
        "coins": 0, "high_score": 0, "unlocked_level": 1,
        "completed_levels": [], "best_scores": {}, "upgrades": [],
        "accessories": [], "equipped_accessory": None, "achievements": [],
        "music": True, "sound": True, "difficulty": 1, "endless_best": 0,
        "controls": "Hybrid",
        "timer_display": "Both",
        "display_mode": "Windowed", "window_size": [800, 640],
        "graphics_quality": "High", "fps_limit": 60,
        "best_times": {},
        "speed_best": 0, "survival_best": 0, "survival_seconds": 0,
        "relaxation_berries": 0,
        "owned_bears": ["Brown Bear"], "selected_bear": "Brown Bear",
        "music_volume": 40, "effects_volume": 70, "ambient_volume": 25,
        "pending_shop": 0, "regional_result": None, "stars": {}, "region_rewards": [], "save_version": SAVE_VERSION,
    }


def load_profiles(path):
    """Migrate a single-player save into the default Player profile."""
    try:
        raw = window.bearAccount.readSave(STORAGE_KEY)
        if not raw:
            name = str(window.bearAccount.playerName or "Player")
            return {name: new_save()}, name, ""
        data = json.loads(str(raw))
    except FileNotFoundError:
        return {"Player": new_save()}, "Player", ""
    except Exception:
        return {"Player": new_save()}, "Player", "Could not read the save. Playing without saving."
    if not isinstance(data, dict):
        return {"Player": new_save()}, "Player", "Invalid save. Playing without saving."
    if "profiles" not in data:
        return {"Player": normalize_player(data)}, "Player", ""
    rows = data["profiles"]
    if not isinstance(rows, dict) or not rows or any(
        not name.strip() or len(name) > 20 or not isinstance(row, dict)
        for name, row in rows.items()
    ):
        return {"Player": new_save()}, "Player", "Invalid profiles. Playing without saving."
    profiles = {}
    for name, row in rows.items():
        profiles[name] = normalize_player(row)
    active = data.get("active_profile")
    if not isinstance(active, str) or active not in profiles:
        active = next(iter(profiles))
    return profiles, active, ""


def migrate_legacy(data):
    """Keep old scores and purchases; map old locations to their new IDs."""
    data = data.copy()
    completed = data.get("completed_levels", [])
    if not isinstance(completed, list):
        completed = []
    old_ids = [n for n in completed if type(n) is int and n in LEGACY_LEVEL_MAP]
    data["completed_levels"] = sorted(LEGACY_LEVEL_MAP[n] for n in old_ids)
    scores = data.get("best_scores", {})
    data["best_scores"] = {str(new): scores[str(old)] for old, new in LEGACY_LEVEL_MAP.items()
                           if isinstance(scores, dict) and str(old) in scores}
    unlocked = data.get("unlocked_level", 1)
    if type(unlocked) is not int:
        unlocked = 1
    # Keep access to every previously unlocked location, even if new levels precede it.
    data["unlocked_level"] = max([1] + [new for old, new in LEGACY_LEVEL_MAP.items() if old <= unlocked])
    data["pending_shop"] = 0
    data["stars"] = {str(n): 1 for n in data["completed_levels"]}
    data["save_version"] = SAVE_VERSION
    return data


def normalize_player(data):
    """Fill in missing and invalid fields from older player records."""
    if data.get("save_version") != SAVE_VERSION:
        data = migrate_legacy(data)
    saved = new_save()

    for key in ("coins", "high_score", "unlocked_level"):
        if type(data.get(key)) is int and data[key] >= 0:
            saved[key] = data[key]
    completed = data.get("completed_levels")
    if isinstance(completed, list):
        valid_levels = set()
        for level in completed:
            if type(level) is int and 1 <= level <= len(LEVELS):
                valid_levels.add(level)
        saved["completed_levels"] = sorted(valid_levels)

    last_completed = max(saved["completed_levels"], default=0)
    unlocked = max(saved["unlocked_level"], last_completed + 1)
    saved["unlocked_level"] = min(unlocked, len(LEVELS))

    # JSON uses strings as dictionary keys, so level 1 is stored under "1".
    scores = data.get("best_scores")
    if isinstance(scores, dict):
        for level in range(1, len(LEVELS) + 1):
            key = str(level)
            score = scores.get(key)
            if type(score) is int and score >= 0:
                saved["best_scores"][key] = score
    # Best completion times are elapsed gameplay seconds, not time remaining.
    times = data.get("best_times")
    if isinstance(times, dict):
        for level in saved["completed_levels"]:
            key = str(level)
            value = times.get(key)
            if type(value) in (int, float) and 0 <= value < float("inf"):
                saved["best_times"][key] = value
    best_level_score = max(saved["best_scores"].values(), default=0)
    saved["high_score"] = max(saved["high_score"], best_level_score)
    for key, catalog in (("upgrades", UPGRADES), ("accessories", ACCESSORIES)):
        owned = data.get(key)
        if isinstance(owned, list):
            saved[key] = [item[0] for item in catalog if item[0] in owned]
    equipped = data.get("equipped_accessory")
    if equipped in saved["accessories"]:
        saved["equipped_accessory"] = equipped
    saved["achievements"] = [
        region[3] for index, region in enumerate(REGIONS, 1)
        if REGION_ENDS[index - 1] in saved["completed_levels"] or
        (isinstance(data.get("achievements"), list) and region[3] in data["achievements"])
    ]
    for key in ("music", "sound"):
        if type(data.get(key)) is bool:
            saved[key] = data[key]
    for key in ("music_volume", "effects_volume", "ambient_volume"):
        if type(data.get(key)) is int:
            saved[key] = max(0, min(100, data[key]))
    if type(data.get("difficulty")) is int and 0 <= data["difficulty"] < len(DIFFICULTIES):
        saved["difficulty"] = data["difficulty"]
    if data.get("controls") in CONTROL_MODES:
        saved["controls"] = data["controls"]
    if data.get("timer_display") in TIMER_DISPLAYS:
        saved["timer_display"] = data["timer_display"]
    if type(data.get("endless_best")) is int and data["endless_best"] >= 0:
        saved["endless_best"] = data["endless_best"]
    for key in ("speed_best", "survival_best", "relaxation_berries"):
        if type(data.get(key)) is int and data[key] >= 0:
            saved[key] = data[key]
    survival = data.get("survival_seconds")
    if type(survival) in (int, float) and 0 <= survival < float("inf"):
        saved["survival_seconds"] = survival
    pending = data.get("pending_shop")
    if type(pending) is int and pending in REGION_ENDS and pending in saved["completed_levels"]:
        saved["pending_shop"] = pending
    stars = data.get("stars", {})
    if isinstance(stars, dict):
        saved["stars"] = {str(n): max(1, min(3, stars.get(str(n), 1)))
                          if type(stars.get(str(n), 1)) is int else 1
                          for n in saved["completed_levels"]}
    rewards = data.get("region_rewards", [])
    if isinstance(rewards, list):
        saved["region_rewards"] = [n for n in REGION_ENDS if n in rewards]
    # A snapshot survives shop purchases and application restarts.
    result = data.get("regional_result")
    if isinstance(result, dict):
        level = result.get("level")
        if type(level) is int and level in REGION_ENDS and level in saved["completed_levels"]:
            clean = {"level": level}
            for key in ("score", "coins", "bonus", "stars", "progress"):
                value = result.get(key)
                clean[key] = value if type(value) is int and value >= 0 else None
            for key in ("remaining", "elapsed", "best_time"):
                value = result.get(key)
                clean[key] = value if type(value) in (int, float) and 0 <= value < float("inf") else None
            saved["regional_result"] = clean
    owned_bears = data.get("owned_bears", [])
    if isinstance(owned_bears, list):
        saved["owned_bears"] = [row[0] for row in CHARACTERS
                               if row[0] == "Brown Bear" or row[0] in owned_bears]
    if data.get("selected_bear") in saved["owned_bears"]:
        saved["selected_bear"] = data["selected_bear"]
    for key, options in (("display_mode", DISPLAY_MODES), ("graphics_quality", QUALITY_MODES), ("fps_limit", FPS_LIMITS)):
        if data.get(key) in options:
            saved[key] = data[key]
    size = data.get("window_size")
    if isinstance(size, list) and len(size) == 2 and all(type(n) is int and 1 <= n <= 8192 for n in size):
        saved["window_size"] = size
    return saved


def write_save(path, saved):
    """Keep each browser’s profiles across visits."""
    try:
        window.bearAccount.writeSave(STORAGE_KEY, json.dumps(saved))
    except Exception as error:
        raise OSError("Browser storage unavailable") from error


# MUSIC AND SOUND
# The Audio class lists the melody notes and berry pitches in hertz.
def synthesize(notes, volume):
    """Build original music and sounds from short, softly faded tones."""
    sample_rate, _, channels = pygame.mixer.get_init()
    samples = array("h")
    for frequency, duration in notes:
        length = int(sample_rate * duration)
        for index in range(length):
            time = index / sample_rate
            fade = min(1, time / 0.012, (duration - time) / 0.045)
            phase = math.tau * frequency * time
            wave = 0.8 * math.sin(phase) + 0.2 * math.sin(phase * 2)
            sample = int(32767 * volume * fade * wave)
            # Stereo buffers need one copy of each sample per speaker.
            samples.extend([sample] * channels)
    return pygame.mixer.Sound(buffer=samples.tobytes())


# Original melodies: MIDI note numbers (0 is a rest), seconds per beat, instrument.
REGION_MUSIC = [
    ("Little Bear's Journey", [60,64,67,69,67,64,62,0,62,65,69,72,69,65,64,0], .38, "flute"),
    ("Falling Leaves", [57,60,64,67,64,60,59,0,55,59,62,65,62,59,57,0], .46, "pluck"),
    ("Frozen Footsteps", [72,76,79,83,79,76,74,0,71,74,78,81,78,74,72,0], .48, "bell"),
    ("Woodland Whispers", [69,72,76,81,79,76,72,0,65,69,72,77,76,72,69,0], .34, "bell"),
    ("Beneath the Stars", [60,67,74,76,74,67,64,0,57,64,71,72,71,64,60,0], .58, "pad"),
    ("Into the Wild", [48,55,60,62,60,55,53,55,50,57,62,65,62,57,55,0], .25, "drum"),
    ("Before the Storm", [45,48,52,53,52,48,43,0,43,46,50,53,50,46,45,0], .35, "bass"),
    ("Heart of the Mountain", [40,40,47,52,48,47,43,40,43,43,50,55,52,50,47,0], .24, "bass"),
    ("Crystal Echoes", [76,79,83,86,83,79,74,0,74,78,81,85,81,78,76,0], .43, "bell"),
    ("The Berry Master's Journey", [60,67,72,76,74,72,67,0,65,69,72,77,76,74,72,0], .32, "brass"),
]
SCREEN_MUSIC = {
    "menu": ("The Little Bear Theme", [60,64,67,64,62,65,69,65,64,67,72,67,65,62,60,0], .42, "flute"),
    "map": ("A Journey Through the Woods", [55,60,64,67,65,64,62,0,57,62,65,69,67,65,60,0], .46, "pluck"),
    "shop": ("Woodland Merchant", [67,71,74,71,69,72,76,72,65,69,72,69,67,64,67,0], .28, "pluck"),
}


def make_track(spec):
    """Synthesize two phrases with bass accompaniment and a soft instrument envelope."""
    _, notes, beat, instrument = spec
    rate, _, channels = pygame.mixer.get_init()
    samples = array("h")
    harmonics = {"flute": (.12,.03), "pluck": (.35,.15), "bell": (.15,.33),
                 "pad": (.10,.04), "drum": (.45,.20), "bass": (.35,.12), "brass": (.45,.25)}
    h2, h3 = harmonics[instrument]
    for phrase in range(2):
        for j, note in enumerate(notes):
            frequency = 440 * 2 ** ((note - 69) / 12) if note else 0
            bass_note = notes[(j // 4) * 4] or 60
            bass = 440 * 2 ** ((bass_note - 24 - 69) / 12)
            for i in range(int(rate * beat)):
                t = i / rate
                envelope = max(0, min(1, t / .025, (beat - t) / .06))
                phase = math.tau * frequency * t
                lead = (math.sin(phase) + h2 * math.sin(2 * phase) + h3 * math.sin(3 * phase)) if note else 0
                if instrument in ("pluck", "bell", "drum"):
                    lead *= math.exp(-t * 5)
                backing = math.sin(math.tau * bass * t) * .35
                if phrase:
                    backing += .12 * math.sin(math.tau * bass * 1.5 * t)
                value = int(32767 * .17 * envelope * (lead * .65 + backing))
                samples.extend([value] * channels)
    return pygame.mixer.Sound(buffer=samples.tobytes())


def make_ambience(region):
    """Create quiet procedural wind, rain, chirps or magical tones."""
    rate, _, channels = pygame.mixer.get_init()
    duration = 5
    rng = random.Random(100 + region)
    samples = array("h")
    noise = 0
    for i in range(rate * duration):
        t = i / rate
        noise = .94 * noise + .06 * rng.uniform(-1, 1)
        swell = .5 + .5 * math.sin(math.tau * t / duration)
        wind = noise * (.35 + .65 * swell)
        chirp = math.sin(math.tau * (900 + region * 120) * t) * max(0, math.sin(t * 3 + region)) ** 18
        if region in (0, 5):
            wave = wind * .35 + chirp * .22
        elif region in (1, 2, 6, 7):
            wave = wind * (1.0 if region == 6 else .65)
            if region in (6, 7):
                wave += .12 * math.sin(math.tau * (43 + region) * t) * swell
        else:
            wave = .22 * math.sin(math.tau * (220 + region * 22) * t) * swell + chirp * .10
        fade = min(1, t / .12, (duration - t) / .12)
        samples.extend([int(32767 * .20 * wave * fade)] * channels)
    return pygame.mixer.Sound(buffer=samples.tobytes())


class Audio:
    def __init__(self):
        self.effects = []
        self.channel = None
        self.tracks = {}
        self.ambiences = {}
        self.active_track = None
        self.active_region = None
        self.music_slot = 0
        self.cues = {}
        mixer = pygame.mixer.get_init()
        if mixer is None or mixer[1] != -16:
            return
        pygame.mixer.set_num_channels(16)
        pygame.mixer.set_reserved(3)
        self.music_channels = [pygame.mixer.Channel(0), pygame.mixer.Channel(1)]
        self.channel = self.music_channels[0]
        self.ambient_channel = pygame.mixer.Channel(2)
        self.effects = [synthesize([(pitch, .08), (pitch * 1.25, .13)], .24)
                        for pitch in (390, 480, 580, 690, 820)]
        self.effects.append(synthesize([(240, .10), (160, .18)], .24))
        for name, notes in {
            "win": [(523,.13),(659,.13),(784,.32)],
            "region": [(523,.15),(659,.15),(784,.15),(1047,.5)],
            "victory": [(523,.2),(659,.2),(784,.2),(1047,.3),(784,.2),(1047,.7)],
            "loss": [(392,.22),(330,.22),(262,.5)],
            "countdown": [(440,.10)],
            "curse_warning": [(330,.12),(247,.15),(196,.25)],
            "curse_awake": [(280,.09),(420,.12)],
            "fox_steal": [(660,.07),(440,.08),(330,.12)],
            "magic_Clock": [(440,.08),(660,.12),(880,.18)],
            "magic_Heart": [(523,.12),(659,.12),(523,.2)],
            "magic_Rainbow": [(523,.08),(659,.08),(784,.08),(1047,.25)],
            "magic_Frozen": [(1047,.1),(784,.15),(659,.2)],
            "magic_Magnet": [(330,.1),(495,.1),(740,.2)],
            "magic_Mystery": [(440,.1),(587,.1),(932,.25)],
        }.items():
            self.cues[name] = synthesize(notes, .25)

    def play(self, effect, saved):
        if self.channel is None or not saved["sound"]:
            return
        sound = self.effects[effect] if isinstance(effect, int) else self.cues[effect]
        sound.set_volume(saved["effects_volume"] / 100)
        sound.play()

    def update(self, state, level, saved, remaining=None):
        """Select audio by screen, crossfade only when a track changes."""
        if self.channel is None:
            return
        region = region_for(level) if state in ("play", "result") else None
        key = region if region is not None else (state if state in ("map", "shop") else "menu")
        volume = saved["music_volume"] / 100 if saved["music"] else 0
        if state == "play" and remaining is not None and remaining <= 10:
            volume *= .45
        if self.active_track != key:
            if key not in self.tracks:
                spec = REGION_MUSIC[key] if isinstance(key, int) else SCREEN_MUSIC[key]
                self.tracks[key] = make_track(spec)
            self.channel.fadeout(650)
            self.music_slot = 1 - self.music_slot
            self.channel = self.music_channels[self.music_slot]
            self.channel.stop()
            self.channel.set_volume(volume)
            self.channel.play(self.tracks[key], loops=-1, fade_ms=650)
            self.active_track = key
        self.channel.set_volume(volume)
        ambient_region = region if state == "play" else None
        if ambient_region != self.active_region:
            self.ambient_channel.stop()
            if ambient_region is not None:
                if ambient_region not in self.ambiences:
                    self.ambiences[ambient_region] = make_ambience(ambient_region)
                self.ambient_channel.play(self.ambiences[ambient_region], loops=-1, fade_ms=500)
            self.active_region = ambient_region
        self.ambient_channel.set_volume(saved["ambient_volume"] / 100)


# BEAR, FOX AND BERRY SHAPES
# These functions draw the sprites from circles, ellipses, rectangles, and polygons.
def draw_berry(screen, position, kind, scale=1):
    x, y = map(int, position)
    color = BERRIES[kind][1]
    radius = int(11 * scale)
    pygame.draw.circle(screen, BERRY_COLORS["Outline"], (x, y + 1), radius + 2)
    pygame.draw.circle(screen, color, (x, y), radius)
    if kind == SPOILED_BERRY:
        # The cross identifies spoiled berries even without seeing their color.
        mark = radius // 2
        warning = UI_COLORS["Warning"]
        pygame.draw.line(screen, warning, (x - mark, y - mark), (x + mark, y + mark), 3)
        pygame.draw.line(screen, warning, (x - mark, y + mark), (x + mark, y - mark), 3)
        return
    pygame.draw.circle(screen, CREAM, (x - radius // 3, y - radius // 3), max(1, radius // 5))
    pygame.draw.ellipse(screen, BERRY_COLORS["Leaf"], (x, y - radius - 5, radius, 7))


def draw_magic_berry(screen, position, kind, pulse=0):
    """Draw a glowing berry with a symbol so color is not the only clue."""
    x, y = map(int, position)
    color = MAGIC_BERRIES[kind][0]
    pygame.draw.circle(screen, color, (x, y), 22 + int(2 * math.sin(pulse * 5)), 2)
    pygame.draw.circle(screen, CREAM, (x, y), 16)
    pygame.draw.circle(screen, color, (x, y), 13)
    pygame.draw.ellipse(screen, BERRY_COLORS["Leaf"], (x, y-19, 13, 6))
    if kind == "Rainbow":
        for index, stripe in enumerate(("#e86b79", "#f5bc59", "#80bd77", "#738be3")):
            pygame.draw.arc(screen, stripe, (x-10+index*2, y-9+index*2, 20-index*4, 20-index*4), 0, math.pi, 2)
    elif kind == "Clock":
        pygame.draw.circle(screen, INK, (x, y), 9, 2)
        pygame.draw.lines(screen, INK, False, [(x, y-6), (x, y), (x+5,y+3)], 2)
    elif kind == "Heart":
        pygame.draw.circle(screen, CREAM, (x-4,y-3), 5)
        pygame.draw.circle(screen, CREAM, (x+4,y-3), 5)
        pygame.draw.polygon(screen, CREAM, [(x-9,y-1),(x+9,y-1),(x,y+10)])
    elif kind == "Frozen":
        for angle in (0, math.pi/3, 2*math.pi/3):
            dx, dy = math.cos(angle)*9, math.sin(angle)*9
            pygame.draw.line(screen, INK, (x-dx,y-dy), (x+dx,y+dy), 2)
    elif kind == "Magnet":
        pygame.draw.arc(screen, INK, (x-8,y-8,16,17), math.pi, math.tau, 4)
        pygame.draw.line(screen, INK, (x-6,y-7),(x-6,y+1),4)
        pygame.draw.line(screen, INK, (x+6,y-7),(x+6,y+1),4)
    else:
        pygame.draw.arc(screen, INK, (x-6,y-9,12,12), -0.6, math.pi, 2)
        pygame.draw.line(screen, INK, (x+5,y-2),(x,y+4),2)
        pygame.draw.circle(screen, INK, (x,y+8),2)


def draw_bear(screen, position, accessory, character="Brown Bear", walk=0):
    """Draw the selected bear, with alternating feet when walking."""
    x, y = map(int, position)
    fur, dark, muzzle = CHARACTER_COLORS[character]
    pygame.draw.ellipse(screen, BEAR_COLORS["Shadow"], (x - 25, y + 17, 50, 13))
    for side in (-1, 1):
        step = int(math.sin(walk) * 5 * side) if walk else 0
        pygame.draw.ellipse(screen, dark, (x + side * 11 - 7, y + 15 + step, 14, 13))
    y += int(abs(math.sin(walk)) * 3) if walk else 0
    pygame.draw.ellipse(screen, dark, (x - 21, y - 4, 42, 30))
    pygame.draw.ellipse(screen, fur, (x - 18, y - 5, 36, 29))
    for side in (-1, 1):
        pygame.draw.circle(screen, dark, (x + side * 16, y - 20), 9)
        pygame.draw.circle(screen, muzzle, (x + side * 16, y - 20), 5)
    pygame.draw.circle(screen, fur, (x, y - 7), 20)
    if character == "Panda":
        for side in (-1, 1):
            pygame.draw.ellipse(screen, dark, (x + side * 8 - 5, y - 17, 10, 12))
    pygame.draw.ellipse(screen, muzzle, (x - 11, y - 4, 22, 13))
    pygame.draw.circle(screen, INK, (x, y - 1), 3)
    for side in (-1, 1):
        pygame.draw.circle(screen, CREAM if character in ("Black Bear", "Panda") else INK,
                           (x + side * 8, y - 11), 2)
    if accessory == "Red Scarf" or accessory in REGION_SCARVES:
        scarf_color = BEAR_COLORS["Red Scarf"] if accessory == "Red Scarf" else SCARF_COLORS[REGION_SCARVES.index(accessory)]
        pygame.draw.rect(screen, scarf_color, (x - 16, y + 10, 32, 6), border_radius=3)
        pygame.draw.rect(screen, scarf_color, (x + 7, y + 13, 8, 12), border_radius=2)
    elif accessory == "Explorer Hat":
        pygame.draw.rect(screen, BEAR_COLORS["Explorer Hat"][0], (x - 13, y - 34, 26, 13), border_radius=4)
        pygame.draw.ellipse(screen, BEAR_COLORS["Explorer Hat"][1], (x - 23, y - 25, 46, 8))
    elif accessory == "Golden Crown":
        pygame.draw.polygon(screen, GOLD, [
            (x - 15, y - 22), (x - 17, y - 35), (x - 8, y - 30),
            (x, y - 39), (x + 8, y - 30), (x + 17, y - 35), (x + 15, y - 22),
        ])


def draw_fox(screen, position, facing=1, walk=0, stolen_kind=None):
    """Draw a sneaky fox in the same rounded style as the bear."""
    x, y = map(int, position)
    fur = FOX_COLORS["Fur"]
    dark = FOX_COLORS["Outline"]
    cream = FOX_COLORS["Cream"]
    paw = FOX_COLORS["Paw"]
    # Mirror the tail and nose as the fox changes direction.
    facing = 1 if facing >= 0 else -1
    pygame.draw.ellipse(screen, FOX_COLORS["Shadow"], (x-24, y+17, 48, 11))
    y -= int(abs(math.sin(walk)) * 3)
    tail_x = x - facing * 25
    tail_y = y + 5 + int(math.sin(walk) * 3)
    pygame.draw.ellipse(screen, dark, (tail_x-15, tail_y-11, 30, 20))
    pygame.draw.ellipse(screen, fur, (tail_x-13, tail_y-9, 26, 16))
    tip_x = tail_x - facing * 8
    pygame.draw.ellipse(screen, cream, (tip_x-6, tail_y-7, 12, 12))
    for side in (-1, 1):
        step = int(math.sin(walk) * 4 * side)
        pygame.draw.ellipse(screen, paw, (x+side*10-6, y+13+step, 12, 10))
    pygame.draw.ellipse(screen, dark, (x-19, y-4, 38, 26))
    pygame.draw.ellipse(screen, fur, (x-17, y-4, 34, 23))
    pygame.draw.ellipse(screen, cream, (x-8, y+2, 16, 15))
    # Tall triangular ears, rather than the bear's round ears.
    for side in (-1, 1):
        pygame.draw.polygon(screen, dark, [(x+side*18,y-10), (x+side*15,y-35), (x+side*4,y-19)])
        pygame.draw.polygon(screen, FOX_COLORS["Ear"], [(x+side*15,y-15), (x+side*14,y-29), (x+side*8,y-19)])
    pygame.draw.ellipse(screen, dark, (x-21, y-23, 42, 35))
    pygame.draw.ellipse(screen, fur, (x-19, y-22, 38, 32))
    pygame.draw.ellipse(screen, cream, (x-18, y-8, 22, 14))
    pygame.draw.ellipse(screen, cream, (x-4, y-8, 22, 14))
    nose_x = x + facing * 5
    pygame.draw.ellipse(screen, cream, (nose_x-10, y-5, 20, 14))
    pygame.draw.circle(screen, INK, (nose_x, y-1), 3)
    for side in (-1, 1):
        eye_x = x + side * 9
        pygame.draw.ellipse(screen, INK, (eye_x-3, y-13, 5, 5))
        pygame.draw.circle(screen, CREAM, (eye_x-1, y-12), 1)
        pygame.draw.line(screen, dark, (eye_x-3,y-16), (eye_x+3,y-15), 2)
    pygame.draw.arc(screen, dark, (nose_x-5,y,10,7), math.pi, math.tau, 1)
    if stolen_kind is not None:
        draw_berry(screen, (nose_x + facing*13, y+7), stolen_kind, .65)


class Game:
    def __init__(self, save_path=SAVE_PATH):
        pygame.display.set_mode((WIDTH, HEIGHT))
        self.screen = pygame.Surface((WIDTH, HEIGHT))
        self.portrait = False
        self.field = FIELD.copy()
        pygame.display.set_caption(GAME_TITLE)
        self.clock = pygame.time.Clock()
        self.fonts = {n: pygame.font.Font(None, n) for n in (20, 24, 30, 42, 58)}
        self.audio = Audio()
        self.save_path = save_path
        self.profiles, self.player_name, self.warning = load_profiles(save_path)
        self.saved = self.profiles[self.player_name]
        self.dev_backup = None
        self.dev_open = False
        self.dev_tab = "Player"
        self.dev_level = 1
        self.dev_god = self.dev_time = self.dev_freeze = self.dev_hitboxes = self.dev_stats = False
        self.dev_speed = 1
        self.dev_weather = None
        self.focus_paused = False
        self.display_notice = ""
        self.apply_display()
        self.player_page = 0
        self.board_page = 0
        self.new_name = ""
        self.name_error = ""
        self.player_to_delete = None
        self.saving = not self.warning
        # The last active profile supplies display preferences only until selected.
        self.selecting_startup_player = True
        self.state = "players"
        self.help_tab = "Controls"
        self.page = 0
        self.map_half = 0
        self.shop_page = 0
        self.shop_department = "Upgrades"
        self.achievement_page = 0
        self.endless = False
        self.mode = "adventure"
        self.endless_round = 0
        self.level = 1
        self.phone = getattr(window, "phoneControls", None)
        self.phone_active = False
        self.phone_options = []
        self.phone_details = []
        self.phone_snapshot = None
        self.touch_target = None
        self.buttons = []
        self.running = True
        self.session_score = 0
        self.animation_time = 0
        self.scene = pygame.Surface((WIDTH, HEIGHT))
        rng = random.Random(41)
        self.decorations = [(rng.randrange(34, 766), rng.randrange(125, 608))
                            for _ in range(80)]
        self.weather = [(rng.random(), rng.random(), rng.random()) for _ in range(64)]
        self.page = region_for(self.saved["unlocked_level"])
        self.map_half = ((self.saved["unlocked_level"] - 1) % 10) // 5
        # Pending shop/results belong to the profile the player actually selects.

    def save(self):
        if self.saving and self.dev_backup is None and not self.selecting_startup_player:
            try:
                write_save(self.save_path, {
                    "active_profile": self.player_name,
                    "profiles": self.profiles,
                })
                self.warning = ""
            except OSError:
                self.warning = "Progress is in memory. Browser storage is unavailable."

    def show(self, state):
        # A completed region must be followed by a shop visit.
        if self.selecting_startup_player:
            if state not in ("players", "new_player"):
                state = "players"
        elif self.saved["pending_shop"] and state not in ("shop", "display"):
            state = "shop"
        elif self.saved["regional_result"] and state not in ("regional_result", "display"):
            state = "regional_result"
        if self.state == "new_player":
            pygame.key.stop_text_input()
        if state == "shop":
            self.shop_return = self.state
        self.state = state
        self.touch_target = None
        self.buttons.clear()

    # PLAYER PROFILES AND LEADERBOARD
    # Each player gets their own progress, shop purchases, and audio settings.
    def switch_player(self, name, save_selection=True):
        self.save()  # Save the outgoing profile before changing it.
        self.selecting_startup_player = False
        self.player_name = name
        self.saved = self.profiles[name]
        self.apply_display()
        self.session_score = 0
        self.page = region_for(self.saved["unlocked_level"])
        self.map_half = ((self.saved["unlocked_level"] - 1) % 10) // 5
        self.shop_page = 0
        self.shop_department = "Upgrades"
        if save_selection:
            self.save()
        self.show("menu")

    def confirm_delete_player(self, name):
        if not self.selecting_startup_player and self.dev_backup is None and self.saving and len(self.profiles) > 1 and name in self.profiles:
            self.player_to_delete = name
            self.show("delete_player")

    def delete_player(self):
        name = self.player_to_delete
        if self.selecting_startup_player or self.dev_backup is not None or not self.saving or len(self.profiles) <= 1 or name not in self.profiles:
            return

        # Write the updated list before removing the profile from the running game.
        remaining = self.profiles.copy()
        del remaining[name]
        active = self.player_name
        if name == active:
            active = next(iter(remaining))
        try:
            write_save(self.save_path, {"active_profile": active, "profiles": remaining})
        except OSError:
            self.warning = "Could not delete this player. Check the save folder permissions."
            return

        self.warning = ""
        self.profiles = remaining
        if name == self.player_name:
            self.player_name = active
            self.saved = self.profiles[active]
            self.switch_player(active, save_selection=False)
        last_page = (len(remaining) - 1) // 5
        self.player_page = min(self.player_page, last_page)
        self.board_page = min(self.board_page, last_page)
        self.player_to_delete = None
        self.show("players")

    def start_new_player(self):
        self.new_name = ""
        self.name_error = ""
        self.show("new_player")
        if not self.phone_active:
            pygame.key.start_text_input()

    def create_player(self):
        name = " ".join(self.new_name.split())
        if not name:
            self.name_error = "Enter a player name."
        elif any(name.casefold() == existing.casefold() for existing in self.profiles):
            self.name_error = "That name is already in use."
        else:
            self.profiles[name] = new_save()
            self.switch_player(name)

    def ranked_players(self):
        # Highest single-level score wins. Break ties by completed levels, then name.
        return sorted(self.profiles, key=lambda name: (
            -self.profiles[name]["high_score"],
            -len(self.profiles[name]["completed_levels"]),
            name.casefold(),
        ))

    def page_players(self, attribute, direction):
        last_page = (len(self.profiles) - 1) // 5
        setattr(self, attribute, max(0, min(last_page, getattr(self, attribute) + direction)))
        self.buttons.clear()

    # LEVEL SETUP AND SPAWNING
    # The strongest owned basket and fastest owned paws apply automatically.
    def resume_adventure(self):
        """Play the first unfinished unlocked level, or replay the campaign."""
        if self.saved["pending_shop"]:
            self.show("shop")
            return
        for level in range(1, self.saved["unlocked_level"] + 1):
            if level not in self.saved["completed_levels"]:
                self.start_level(level)
                return
        self.start_level(1)

    def leave_region_shop(self):
        """Show the saved finale results after shopping, including after a restart."""
        level = self.saved["pending_shop"]
        if not level:
            return
        if not self.saved["regional_result"]:
            # Older saves have no exact last-round statistics; do not invent them.
            self.saved["regional_result"] = {"level": level}
        self.saved["pending_shop"] = 0
        self.save()
        self.show("regional_result")

    def leave_regional_result(self, action):
        result = self.saved["regional_result"]
        if not result:
            self.show("menu")
            return
        level = result["level"]
        self.saved["regional_result"] = None
        self.save()
        if action == "replay":
            self.start_level(level)
        elif action == "next" and level < len(LEVELS):
            self.start_level(level + 1)
        else:
            self.show("map" if action == "map" else "menu")

    def start_level(self, level, endless=False, mode="adventure"):
        """Initialize campaign, endless or a standalone game mode."""
        if self.saved["pending_shop"]:
            self.show("shop")
            return
        if self.saved["regional_result"]:
            self.show("regional_result")
            return
        if not 1 <= level <= len(LEVELS):
            return
        if mode == "adventure" and not endless and level > self.saved["unlocked_level"]:
            return
        self.resize_round(starting=True)
        self.focus_paused = False
        self.mode = "endless" if endless else mode
        self.mode_elapsed = 0.0
        self.finale = FINALES.get(level) if self.mode == "adventure" else None
        self.finale_rich = 0
        self.finale_types = set()
        self.finale_combo = 0
        self.finale_magic = 0
        self.mode_berries = 0
        self.endless = endless
        self.level = level
        self.page = region_for(level)
        self.map_half = ((level - 1) % 10) // 5
        # Level numbers start at 1, but list positions start at 0.
        _, self.target, self.remaining = LEVELS[level - 1]
        owned = self.saved["upgrades"]
        _, time_factor, score_factor, hearts = DIFFICULTIES[self.saved["difficulty"]]
        self.remaining *= time_factor
        self.target = round(self.target * score_factor)
        if endless:
            self.target = round((2400 + self.endless_round * 350) * score_factor)
            self.remaining = max(35, 75 - self.endless_round) * time_factor
        if "Magical Hourglass" in owned:
            self.remaining += 20
        elif "Extra Time" in owned:
            self.remaining += 10
        # Standalone modes use their own time rules.
        if self.mode == "speed":
            self.remaining = 30.0
        elif self.mode in ("relaxation", "survival"):
            self.remaining = float("inf")
        self.initial_time = self.remaining
        self.timer_bar_capacity = self.remaining
        self.hearts = hearts + int("Heart Pendant" in owned) + int(self.saved["selected_bear"] == "Panda")
        if self.mode == "survival":
            self.hearts = 3 + int("Heart Pendant" in owned) + int(self.saved["selected_bear"] == "Panda")
        self.initial_hearts = self.hearts
        self.poison_shield = "Poison Shield" in owned
        self.guardian = "Guardian Charm" in owned
        self.invulnerable = 0
        self.velocity = pygame.Vector2()
        self.combo = 0
        self.combo_timer = 0
        self.magic_berry = None
        self.magic_spawn_timer = self.next_magic_spawn()
        self.magic_effects = {"Rainbow": 0, "Frozen": 0, "Magnet": 0}
        self.magic_notice = ""
        self.magic_notice_timer = 0
        self.hazard_timer = 4
        self.hazard = None
        self.hazard_cooldown = 0
        self.berry_age = {}
        self.cursed_berries = {}  # Berry identity -> warning time remaining.
        minimum, chance, self.cursed_limit = CURSED_RULES[self.saved["difficulty"]]
        self.cursed_round = (self.mode in ("adventure", "endless", "survival")
                             and level >= minimum and random.random() < chance)
        self.cursed_notice = 3.0 if self.cursed_round else 0.0
        if self.cursed_round:
            self.audio.play("curse_warning", self.saved)
        self.obstacles = []
        self.competitor = pygame.Vector2(self.field.left + 50, self.field.centery)
        self.dev_fox = False
        self.fox_facing = 1
        self.fox_walk = 0
        self.fox_escape = 0
        self.fox_stolen = None
        self.fox_escape_target = self.competitor.copy()
        if self.page >= 5 and self.mode != "relaxation":
            for index in range(min(5, self.page - 3)):
                x = self.field.left + round((125 + index * 120) * self.field.width / FIELD.width)
                y = self.field.top + round((95 if index % 2 == 0 else 325) * self.field.height / FIELD.height)
                self.obstacles.append(pygame.Rect(x, y, 55, 65))

        self.multiplier = 1
        baskets = (
            ("Berry Basket", 1.10),
            ("Large Basket", 1.25),
            ("Golden Basket", 1.50),
            ("Legendary Basket", 2),
            ("Celestial Basket", 3),
        )
        for name, bonus in baskets:
            if name in owned:
                self.multiplier = max(self.multiplier, bonus)

        self.speed = 270
        if "Master Paws" in owned:
            self.speed *= 1.6
        elif "Magical Paws" in owned:
            self.speed *= 1.4
        elif "Swift Paws" in owned:
            self.speed *= 1.2
        if self.saved["selected_bear"] == "Black Bear":
            self.speed *= 1.10
        self.position = pygame.Vector2(self.field.center)
        self.walk_phase = 0
        self.paw_distance = 0
        self.paw_side = 1
        self.pawprints = []
        self.particles = []
        self.coin_fraction = 0
        self.score = 0
        self.round_coins = 0
        self.spawn_timer = 0
        self.berries = []
        self.messages = []
        # Region and difficulty determine berry availability.
        starting, interval, limit = SPAWN_SETTINGS[self.page]
        availability = SPAWN_DIFFICULTY[self.saved["difficulty"]] if self.mode in ("adventure", "endless") else 1.0
        self.spawn_interval = interval / availability
        self.berry_limit = max(1, round(limit * availability))
        for _ in range(min(self.berry_limit, round(starting * availability))):
            self.spawn_berry()
        self.make_scene(self.page)
        self.show("play")

    def spawn_berry(self):
        weights = [berry[3] for berry in BERRIES]
        # Fresh berry rarity stays consistent; spoiled berries become more common.
        region = region_for(self.level)
        if self.mode == "survival":
            weights[SPOILED_BERRY] = min(35, 8 + int(self.mode_elapsed // 20) * 3)
        elif self.mode not in ("relaxation", "speed") and self.level >= FIRST_SPOILED_LEVEL:
            weights[SPOILED_BERRY] = SPOILED_SPAWN_WEIGHT + region * 2
        for _ in range(12):
            position = pygame.Vector2(random.randrange(self.field.left + 25, self.field.right - 25),
                                      random.randrange(self.field.top + 31, self.field.bottom - (55 if self.finale else 25)))
            if (position.distance_to(self.position) > MIN_SPAWN_DISTANCE and
                    all(position.distance_to(berry[0]) > 24 for berry in self.berries) and
                    not any(rect.inflate(24, 24).collidepoint(position) for rect in self.obstacles)):
                kind = random.choices(range(len(BERRIES)), weights)[0]
                self.berries.append((position, kind))
                self.berry_age[id(position)] = 0
                if (kind == SPOILED_BERRY and self.cursed_round and
                        len(self.cursed_berries) < self.cursed_limit and
                        position.distance_to(self.position) > 85 and
                        random.random() < CURSED_SPAWN_CHANCE):
                    self.cursed_berries[id(position)] = CURSED_BERRY_WARNING
                return

    # RESULTS AND REWARDS
    # A clear unlocks the next level. The round's coins and best score are recorded here.
    def finish(self, won, abandoned=False):
        if self.state != "play":
            return
        self.achievement = ""
        if not won and not abandoned:
            self.audio.play("loss", self.saved)
        if self.mode in ("relaxation", "speed", "survival"):
            # Standalone modes never unlock campaign levels or change campaign records.
            self.saved["coins"] += self.round_coins
            if self.mode == "relaxation":
                self.saved["relaxation_berries"] += self.mode_berries
            elif not abandoned:
                key = "speed_best" if self.mode == "speed" else "survival_best"
                self.saved[key] = max(self.saved[key], self.score)
                if self.mode == "survival":
                    self.saved["survival_seconds"] = max(self.saved["survival_seconds"], self.mode_elapsed)
            if self.mode == "speed" and not abandoned and self.remaining <= 0 and self.score > 0 and self.dev_backup is None and self.saving:
                board = getattr(window, "berryScores", None)
                if board:
                    board.record(self.player_name, self.score)
            self.won = won
            self.save()
            self.show("result")
            return
        if self.endless:
            if won:
                self.audio.play("win", self.saved)
            self.saved["coins"] += self.round_coins
            self.session_score += self.score
            self.saved["endless_best"] = max(self.saved["endless_best"], self.session_score)
            self.won = won
            self.save()
            self.show("map" if abandoned else "result")
            return
        best = self.saved["best_scores"]
        key = str(self.level)
        best[key] = max(best.get(key, 0), self.score)
        self.session_score += self.score
        self.saved["high_score"] = max(self.saved["high_score"], self.score)
        self.saved["coins"] += self.round_coins
        if won:
            times = self.saved["best_times"]
            times[key] = min(times.get(key, self.mode_elapsed), self.mode_elapsed)
            stars = 1 + int(self.remaining >= self.initial_time * .25) + int(self.hearts == self.initial_hearts)
            self.saved["stars"][key] = max(stars, self.saved["stars"].get(key, 0))
            completed = self.saved["completed_levels"]
            if self.level not in completed:
                completed.append(self.level)
                completed.sort()
                if self.level in REGION_ENDS:
                    self.achievement = REGIONS[self.page][3]
                    if self.achievement not in self.saved["achievements"]:
                        self.saved["achievements"].append(self.achievement)
            next_level = min(self.level + 1, len(LEVELS))
            self.saved["unlocked_level"] = max(self.saved["unlocked_level"], next_level)
            self.audio.play("victory" if self.level == len(LEVELS) else
                            "region" if self.level in REGION_ENDS else "win", self.saved)
        self.won = won
        if won and self.level in REGION_ENDS:
            level_coins = self.round_coins
            bonus = 0
            if self.level not in self.saved["region_rewards"]:
                bonus = 100 * (self.page + 1)
                self.saved["coins"] += bonus
                self.round_coins += bonus
                self.saved["region_rewards"].append(self.level)
            self.saved["regional_result"] = {
                "level": self.level, "score": self.score, "coins": level_coins,
                "bonus": bonus, "stars": stars, "progress": self.finale_progress(),
                "remaining": max(0.0, self.remaining), "elapsed": self.mode_elapsed,
                "best_time": self.saved["best_times"].get(key),
            }
            self.saved["pending_shop"] = self.level
            self.shop_page = 0
            self.shop_department = "Upgrades"
        self.save()
        self.show("map" if abandoned else "result")

    # SHOP AND AUDIO ACTIONS
    # These methods change saved settings, spend coins, and equip accessories.
    def toggle_audio(self, key):
        self.saved[key] = not self.saved[key]
        if key == "sound" and self.saved["sound"]:
            self.audio.play(0, self.saved)
        self.save()

    def buy_or_equip(self, item, accessory):
        name, price, required, _ = item
        owned = self.saved["accessories" if accessory else "upgrades"]
        if name in owned:
            if accessory:
                equipped = self.saved["equipped_accessory"]
                self.saved["equipped_accessory"] = None if equipped == name else name
                self.save()
            return
        if name in REGION_SCARVES and required not in self.saved["completed_levels"]:
            return
        if self.saved["unlocked_level"] >= required and self.saved["coins"] >= price:
            self.saved["coins"] -= price
            owned.append(name)
            if accessory:
                self.saved["equipped_accessory"] = name
            self.save()

    # MOVEMENT, TIMER, AND PICKUPS
    # This update runs each frame during play. It also handles the magnet and floating score messages.
    # BERRY MAGIC: separate from ordinary berry spawning and scoring.
    def next_magic_spawn(self):
        if self.finale and self.finale[1] == "magic":
            return random.uniform(4, 7)
        return random.uniform(*MAGIC_SPAWN_RANGE)

    def finale_progress(self):
        if not self.finale:
            return 0
        return {"fresh": self.mode_berries, "rich": self.finale_rich,
                "combo": self.finale_combo, "magic": self.finale_magic,
                "types": len(self.finale_types), "time": int(self.mode_elapsed)}[self.finale[1]]

    def goal_complete(self):
        return (self.score >= self.target and
                (not self.finale or self.finale_progress() >= self.finale[2]))

    def update_magic(self, elapsed):
        for kind in self.magic_effects:
            self.magic_effects[kind] = max(0, self.magic_effects[kind] - elapsed)
        self.magic_notice_timer = max(0, self.magic_notice_timer - elapsed)
        if self.magic_berry is not None:
            position, kind, lifetime = self.magic_berry
            lifetime -= elapsed
            if lifetime <= 0:
                self.magic_berry = None
                self.magic_spawn_timer = self.next_magic_spawn()
            elif self.position.distance_to(position) <= 34:
                self.magic_berry = None
                self.magic_spawn_timer = self.next_magic_spawn()
                self.activate_magic(kind, position)
            else:
                self.magic_berry = (position, kind, lifetime)
            return
        self.magic_spawn_timer -= elapsed
        if self.magic_spawn_timer > 0:
            return
        eligible = self.available_magic()
        if not eligible:
            return
        for _ in range(30):
            position = pygame.Vector2(random.randrange(self.field.left+30, self.field.right-30),
                                      random.randrange(self.field.top+80, self.field.bottom-(55 if self.finale else 30)))
            if (position.distance_to(self.position) >= MIN_SPAWN_DISTANCE
                    and not any(rect.inflate(50,50).collidepoint(position) for rect in self.obstacles)
                    and all(position.distance_to(berry[0]) > 38 for berry in self.berries)):
                self.magic_berry = (position, random.choice(eligible), MAGIC_LIFETIME)
                return
        self.magic_spawn_timer = 1  # Retry if no safe space was found.

    def available_magic(self):
        """Avoid time bonuses in fixed-time or untimed modes."""
        if self.mode == "speed":
            return []  # Same 30-second rules for every run; no random power-ups.
        if self.mode == "relaxation":
            return ["Rainbow", "Magnet"]
        if self.mode == "survival":
            return [name for name in MAGIC_BERRIES if name != "Clock"]
        return [name for name, (_, level, _, _) in MAGIC_BERRIES.items() if self.level >= level]

    def activate_magic(self, kind, position):
        collected = kind
        self.finale_magic += 1
        if kind == "Mystery":
            choices = [name for name in self.available_magic() if name != "Mystery"]
            kind = random.choice(choices or ["Rainbow", "Heart", "Frozen", "Magnet"])
        if kind == "Clock":
            if self.mode not in ("adventure", "endless"):
                return
            self.remaining += 5
            # Keep the display scale large enough if magic exceeds starting time.
            self.timer_bar_capacity = max(self.timer_bar_capacity, self.remaining)
            notice = "+5 seconds"
        elif kind == "Heart":
            notice = "+1 heart" if self.hearts < self.initial_hearts else "Hearts already full"
            self.hearts = min(self.initial_hearts, self.hearts + 1)
        else:
            self.magic_effects[kind] = MAGIC_BERRIES[kind][2]
            notice = kind + " power activated!"
        self.magic_notice = ("Mystery: " if collected == "Mystery" else "") + notice
        self.magic_notice_timer = 2.5
        self.berry_burst(position, MAGIC_BERRIES[collected][0])
        self.audio.play("magic_" + collected, self.saved)

    def update_play(self, elapsed, movement_time):
        # Do not count frame overshoot beyond the actual timed deadline.
        if self.mode not in ("relaxation", "survival") and not self.dev_time:
            elapsed = min(elapsed, self.remaining)
        self.mode_elapsed += elapsed
        self.cursed_notice = max(0, self.cursed_notice - elapsed)
        if self.mode not in ("relaxation", "survival"):
            previous_second = math.ceil(self.remaining)
            if not self.dev_time:
                self.remaining = max(0, self.remaining - elapsed)
            if 0 < math.ceil(self.remaining) <= 10 and math.ceil(self.remaining) != previous_second:
                self.audio.play("countdown", self.saved)
            if not self.remaining:
                self.finish(self.mode == "speed")
                return
        owned = self.saved["upgrades"]
        self.invulnerable = max(0, self.invulnerable - elapsed)
        self.combo_timer = max(0, self.combo_timer - elapsed)
        if not self.combo_timer:
            self.combo = 0
        keys = pygame.key.get_pressed()
        movement = pygame.Vector2(0, 0)
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            movement.x -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            movement.x += 1
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            movement.y -= 1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            movement.y += 1
        # Hybrid gives held keyboard keys priority over the cursor.
        controls = self.saved["controls"]
        keyboard_held = any(keys[key] for key in (
            pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP, pygame.K_DOWN,
            pygame.K_a, pygame.K_d, pygame.K_w, pygame.K_s))
        if controls == "Mouse":
            movement.update(0, 0)
        mouse_target = None
        if self.phone_active or controls == "Mouse" or (controls == "Hybrid" and not keyboard_held):
            mouse = self.touch_target if self.phone_active else self.mouse_on_picture(pygame.mouse.get_pos())
            focused = self.phone_active or pygame.mouse.get_focused()
            if mouse and focused and not (self.phone_active and keyboard_held) and self.field.collidepoint(mouse):
                mouse_target = pygame.Vector2(mouse)
                # Match the bear's allowed center positions at the field edges.
                mouse_target.x = max(self.field.left + 25, min(self.field.right - 25, mouse_target.x))
                mouse_target.y = max(self.field.top + 39, min(self.field.bottom - 30, mouse_target.y))
                movement = mouse_target - self.position
        old_position = self.position.copy()
        speed = self.speed
        if self.page == 6 and "Weather Cloak" not in owned:
            speed *= .82
        desired = movement.normalize() * speed if movement else pygame.Vector2()
        # Slow down near the cursor so the bear does not overshoot or jitter.
        if mouse_target is not None and movement_time > 0:
            if movement.length() <= 3:
                desired = pygame.Vector2()
            elif movement.length() < speed * movement_time:
                desired = movement / movement_time
        if self.page == 2 and "Snow Boots" not in owned and self.saved["selected_bear"] != "Polar Bear":
            self.velocity = self.velocity.lerp(desired, min(1, movement_time * 4))
        else:
            self.velocity = desired
        self.position += self.velocity * movement_time
        if self.page == 6 and "Weather Cloak" not in owned:
            self.position.x += math.sin(self.animation_time) * 45 * movement_time
        self.keep_bear_in_field()
        if any(rect.inflate(34, 34).collidepoint(self.position) for rect in self.obstacles):
            self.position = old_position
            self.velocity.update(0, 0)
        self.update_visuals(old_position, elapsed)
        self.update_magic(elapsed)
        if self.mode != "relaxation" and not self.magic_effects["Frozen"] and not self.dev_freeze:
            self.update_hazards(elapsed, movement_time)
        if self.state != "play":
            return

        # Keep each floating score visible for one second.
        visible_messages = []
        for point, value, age in self.messages:
            age += elapsed
            if age < 1:
                visible_messages.append((point, value, age))
        self.messages = visible_messages
        self.spawn_timer += elapsed
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer %= self.spawn_interval
            if len(self.berries) < self.berry_limit:
                self.spawn_berry()

        magnet = 185 if "Mystic Magnet" in owned else (105 if "Berry Magnet" in owned else 0)
        if self.magic_effects["Magnet"]:
            magnet = max(magnet, MAGIC_MAGNET_RANGE)
        if self.saved["selected_bear"] == "Spirit Bear":
            magnet += 40
        # Loop over a copy so we can remove collected berries from the game list.
        for berry in self.berries.copy():
            position, kind = berry
            age = self.berry_age.get(id(position), 0) + elapsed
            self.berry_age[id(position)] = age
            # Spoiled berries persist; fresh berries retain regional expiration rules.
            lifetime = (9 if self.page >= 8 else 18) if kind != SPOILED_BERRY and self.page in (3, 8, 9) else float("inf")
            if age >= lifetime:
                self.berries.remove(berry)
                self.berry_age.pop(id(position), None)
                continue
            if id(position) in self.cursed_berries:
                self.update_cursed_berry(position, elapsed, movement_time)
            elif kind != SPOILED_BERRY and self.page in (4, 8, 9) and not self.magic_effects["Frozen"]:
                position.x = max(self.field.left + 25, min(self.field.right - 25,
                    position.x + math.sin(age * 2 + position.y) * 22 * movement_time))
            distance = self.position.distance_to(position)
            spoiled = kind == SPOILED_BERRY
            if magnet and not spoiled and 30 < distance < magnet:
                pull = min(distance, MAGNET_SPEED * movement_time)
                position += (self.position - position) * (pull / distance)
                distance = self.position.distance_to(position)
            if distance <= 30:
                self.berries.remove(berry)
                self.berry_age.pop(id(position), None)
                self.cursed_berries.pop(id(position), None)
                berry_points = BERRIES[kind][2]
                if spoiled:
                    self.combo = 0
                    if self.poison_shield:
                        self.poison_shield = False
                        points = 0
                    else:
                        points = berry_points
                        if self.level >= 31:
                            self.damage()
                            if self.state != "play":
                                return
                else:
                    self.combo += 1
                    self.finale_combo = max(self.finale_combo, self.combo)
                    self.finale_types.add(kind)
                    self.finale_rich += int(kind in (2, 3, 4))
                    self.combo_timer = 2.5
                    combo_bonus = min(MAX_COMBO_MULTIPLIER, 1 + (self.combo - 1) // 4 * .25)
                    magic_bonus = 2 if self.magic_effects["Rainbow"] else 1
                    points = round(berry_points * self.multiplier * combo_bonus * magic_bonus)
                    # Coin rewards follow the order of the five fresh berries.
                    coins = (2, 3, 5, 7, 10)[kind]
                    if self.saved["selected_bear"] == "Golden Bear":
                        self.coin_fraction += coins * .25
                        bonus = int(self.coin_fraction)
                        coins += bonus
                        self.coin_fraction -= bonus
                    self.mode_berries += 1
                    if self.mode == "relaxation":
                        self.round_coins = min(40, self.round_coins + 1)
                    else:
                        self.round_coins += coins
                self.score = max(0, self.score + points)
                self.messages.append((position, points, 0))
                self.berry_burst(position, BERRIES[kind][1])
                self.audio.play(kind, self.saved)
                if self.mode in ("adventure", "endless") and self.goal_complete():
                    self.finish(True)
                    return
        # Time and magic objectives can complete without a regular berry pickup.
        if self.mode in ("adventure", "endless") and self.goal_complete():
            self.finish(True)

    def update_cursed_berry(self, position, elapsed, movement_time):
        """Warn nearby players, then pursue them until they leave detection range."""
        if self.magic_effects["Frozen"] or self.dev_freeze:
            return
        key = id(position)
        delta = self.position - position
        distance = delta.length()
        if distance > CURSED_BERRY_DETECTION:
            self.cursed_berries[key] = CURSED_BERRY_WARNING
            return
        warning = self.cursed_berries[key]
        if warning > 0:
            self.cursed_berries[key] = max(0, warning - elapsed)
            if warning == CURSED_BERRY_WARNING:
                self.audio.play("curse_awake", self.saved)
            return
        if distance:
            speed = min(CURSED_BERRY_MAX_SPEED, CURSED_BERRY_SPEED +
                        (self.level - 1) * .35 + self.saved["difficulty"] * 8)
            candidate = position + delta * (min(distance, speed * movement_time) / distance)
            if not any(rect.inflate(16, 16).collidepoint(candidate) for rect in self.obstacles):
                position.update(candidate)

    def update_visuals(self, old_position, elapsed):
        """Advance footsteps and short-lived decorative particles."""
        moved = self.position - old_position
        distance = moved.length()
        if distance > .25:
            self.walk_phase += distance / 7
            self.paw_distance += distance
            if self.paw_distance >= 22:
                self.paw_distance %= 22
                direction = moved.normalize()
                sideways = pygame.Vector2(-direction.y, direction.x)
                point = old_position - direction * 13 + sideways * 8 * self.paw_side
                self.pawprints.append((point, 0))
                self.paw_side *= -1
        else:
            self.walk_phase = 0
        self.pawprints = [(point, age + elapsed) for point, age in self.pawprints
                          if age + elapsed < 2.2][-60:]
        self.particles = [(point + velocity * elapsed, velocity, color, age + elapsed)
                          for point, velocity, color, age in self.particles if age + elapsed < .55][-180:]

    def berry_burst(self, position, color):
        for index in range({"Low": 3, "Medium": 5, "High": 8}[self.saved["graphics_quality"]]):
            angle = index * math.tau / 8
            velocity = pygame.Vector2(math.cos(angle), math.sin(angle)) * (45 + index * 7)
            self.particles.append((position.copy(), velocity, color, 0))

    def draw_trails(self):
        overlay = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        overlay.set_clip(self.field)
        for point, age in self.pawprints:
            x, y = map(int, point)
            color = (53, 43, 35, int(105 * (1 - age / 2.2)))
            pygame.draw.ellipse(overlay, color, (x - 5, y - 2, 10, 7))
            for offset in (-4, 0, 4):
                pygame.draw.circle(overlay, color, (x + offset, y - 5), 2)
        self.screen.blit(overlay, (0, 0))

    def draw_particles(self):
        overlay = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        overlay.set_clip(self.field)
        for point, velocity, color, age in self.particles:
            shade = pygame.Color(color)
            shade.a = int(255 * (1 - age / .55))
            pygame.draw.circle(overlay, shade, tuple(map(int, point)), max(1, int(5 * (1 - age / .55))))
        self.screen.blit(overlay, (0, 0))

    def damage(self):
        if self.dev_god or self.mode in ("relaxation", "speed") or self.invulnerable > 0:
            return
        self.invulnerable = 1.5
        if self.guardian:
            self.guardian = False
            return
        self.hearts -= 1
        if self.hearts <= 0:
            self.finish(False)

    def update_hazards(self, elapsed, movement_time):
        # Warning circles give time to leave before a strike.
        if self.page in (6, 7, 8, 9):
            self.hazard_timer -= elapsed
            if self.hazard is None and self.hazard_timer <= 0:
                self.hazard = (self.position.copy(), 1.3)
            if self.hazard is not None:
                center, warning = self.hazard
                warning -= elapsed
                if warning <= 0:
                    if self.position.distance_to(center) < 65:
                        self.damage()
                    self.hazard = None
                    self.hazard_timer = (max(.8, 4 - self.mode_elapsed / 65)
                                         if self.mode == "survival" else max(1.8, 5 - self.page * .25))
                else:
                    self.hazard = (center, warning)
        # The sneaky fox competes for berries in the jungle and final region.
        if (self.page in (5, 9) or self.dev_fox) and self.state == "play":
            self.update_fox(elapsed, movement_time)

    def update_fox(self, elapsed, movement_time):
        """Seek a fresh berry, steal it, then briefly run away carrying it."""
        if self.fox_escape > 0:
            self.fox_escape = max(0, self.fox_escape - elapsed)
            delta = self.fox_escape_target - self.competitor
            speed = FOX_ESCAPE_SPEED
            if self.fox_escape == 0:
                self.fox_stolen = None
        else:
            fresh = [berry for berry in self.berries if berry[1] != SPOILED_BERRY]
            if not fresh:
                self.fox_walk = 0
                return
            berry = min(fresh, key=lambda item: self.competitor.distance_to(item[0]))
            delta = berry[0] - self.competitor
            speed = FOX_SPEED
            if delta.length() < 18:
                self.berries.remove(berry)
                self.berry_age.pop(id(berry[0]), None)
                self.fox_stolen = berry[1]
                self.fox_escape = FOX_ESCAPE_TIME
                self.audio.play("fox_steal", self.saved)
                # Head away from the bear, staying within the field.
                away = self.competitor - self.position
                if not away.length():
                    away = pygame.Vector2(self.fox_facing, 0)
                self.fox_escape_target = self.competitor + away.normalize() * 130
                self.fox_escape_target.x = max(self.field.left+42, min(self.field.right-42, self.fox_escape_target.x))
                self.fox_escape_target.y = max(self.field.top+38, min(self.field.bottom-30, self.fox_escape_target.y))
                return
        if delta.length() > 0:
            if abs(delta.x) > 1:
                self.fox_facing = 1 if delta.x > 0 else -1
            distance = min(delta.length(), speed * movement_time)
            self.competitor += delta.normalize() * distance
            self.fox_walk += distance * .15
        else:
            self.fox_walk = 0

    def begin_mode(self, mode):
        """All three bonus modes are available from the beginning."""
        if mode not in ("relaxation", "speed", "survival"):
            return
        # Relaxation and Speed Run use the meadow; Survival uses storm hazards.
        self.start_level(70 if mode == "survival" else 1, mode=mode)

    def begin_endless(self):
        if len(self.saved["completed_levels"]) != len(LEVELS):
            return
        self.endless_round = 1
        self.session_score = 0
        self.start_level(random.randint(1, len(LEVELS)), True)

    def continue_endless(self):
        self.endless_round += 1
        self.start_level(random.randint(1, len(LEVELS)), True)

    def cycle_difficulty(self):
        self.saved["difficulty"] = (self.saved["difficulty"] + 1) % len(DIFFICULTIES)
        self.save()

    def cycle_controls(self):
        """Cycle through control modes and save the active player's preference."""
        index = CONTROL_MODES.index(self.saved["controls"])
        self.saved["controls"] = CONTROL_MODES[(index + 1) % len(CONTROL_MODES)]
        self.save()

    def cycle_timer_display(self):
        """Cycle through timer styles and remember the player preference."""
        index = TIMER_DISPLAYS.index(self.saved["timer_display"])
        self.saved["timer_display"] = TIMER_DISPLAYS[(index + 1) % len(TIMER_DISPLAYS)]
        self.save()

    def keep_bear_in_field(self):
        self.position.x = max(self.field.left + 25, min(self.field.right - 25, self.position.x))
        self.position.y = max(self.field.top + 39, min(self.field.bottom - 30, self.position.y))

    # SCENERY AND WEATHER
    # The scenery is drawn once per round. Weather is animated separately every frame.
    def make_scene(self, region):
        _, ground, trees, _ = REGIONS[region]
        self.scene.fill(UI_COLORS["Background"])
        pygame.draw.rect(self.scene, ground, self.field, border_radius=24)
        for x, y in self.decorations:
            x = self.field.left + (x - FIELD.left) * self.field.width // FIELD.width
            y = self.field.top + (y - FIELD.top) * self.field.height // FIELD.height
            if region < 2:
                pygame.draw.line(self.scene, trees, (x, y + 4), (x + 2, y - 2), 2)
                if x % 3 == 0:
                    pygame.draw.circle(self.scene, GOLD, (x + 2, y - 3), 3)
            elif region == 2:
                pygame.draw.ellipse(self.scene, SCENERY_COLORS["Snow Patch"], (x - 7, y, 15, 5))
            elif region == 3:
                pygame.draw.line(self.scene, CREAM, (x, y), (x, y + 5), 2)
                pygame.draw.ellipse(self.scene, SCENERY_COLORS["Mushroom"], (x - 5, y - 3, 11, 6))
            else:
                pygame.draw.circle(self.scene, SCENERY_COLORS["Ground Sparkle"], (x, y), 2)
        for index, y in enumerate(range(self.field.top + 66, self.field.bottom - 22, 100)):
            for x in (self.field.left + 29 + index % 2 * 9, self.field.right - 31 - index % 2 * 9):
                pygame.draw.rect(self.scene, SCENERY_COLORS["Tree Trunk"], (x - 3, y, 7, 15))
                for offset in (10, 0, -10):
                    top = y - 27 + offset
                    pygame.draw.polygon(self.scene, trees, [(x, top), (x - 18, top + 23),
                                                           (x + 18, top + 23)])

    def draw_weather(self):
        time = self.animation_time
        region = region_for(self.level) if self.dev_weather is None else self.dev_weather
        width, height = self.field.size
        if region == 4:
            for band in range(3):
                points = [(x, self.field.top + 40 + band * 9 + 13 * math.sin(x / 110 + time * 0.6 + band))
                          for x in range(self.field.left + 11, self.field.right - 4, 11)]
                pygame.draw.lines(self.screen, SCENERY_COLORS["Aurora"][band], False, points, 3)
            flight = (time % 5.5) / 0.65
            if flight < 1:
                x, y = self.field.left + width * (.22 + flight * .52), self.field.top + 43 + flight * 115
                pygame.draw.line(self.screen, CREAM, (x - 42, y - 13), (x, y), 2)
        for index, (seed_x, seed_y, phase) in enumerate(self.weather[:{"Low": 16, "Medium": 32, "High": 64}[self.saved["graphics_quality"]]]):
            x = self.field.left + 12 + (seed_x * (width - 34) + 14 * math.sin(time + phase * 7)) % (width - 34)
            y = self.field.top + 10 + (seed_y * (height - 32) + time * (17 + phase * 19)) % (height - 32)
            rain = (region == 0 and (self.level in (2, 4) or int(time / 8) % 3 == 2))
            rain = rain or (region == 1 and index < 24 and int(time / 6) % 2 == 1)
            if region == 6:
                rain = True
            if self.dev_weather == 0:
                rain = False
            if rain:
                y = self.field.top + 10 + (seed_y * (height - 42) + time * 250) % (height - 42)
                pygame.draw.line(self.screen, SCENERY_COLORS["Rain"], (x, y), (x - 4, y + 12), 1)
            elif region == 1:
                pygame.draw.ellipse(self.screen, SCENERY_COLORS["Falling Leaf"], (x, y, 7, 4))
            elif region == 2:
                pygame.draw.circle(self.screen, SCENERY_COLORS["Snowflake"], (x, y), 1 + int(phase * 3))
            elif region >= 3:
                if math.sin(time * 2 + phase * 12) > 0:
                    pygame.draw.circle(self.screen, GOLD if region == 3 else SCENERY_COLORS["Starlight"],
                                       (x, y), 1 + index % 3)

    # MENUS, MAP, AND SCOREBOARD
    # The draw methods below control labels, button placement, and each screen's layout.
    def text(self, value, x, y, size=24, color=CREAM, center=False):
        if self.phone_active and self.state in ("result", "regional_result") and value:
            self.phone_details.append(str(value))
        image = self.fonts[size].render(str(value), True, color)
        rect = image.get_rect(midtop=(x, y)) if center else image.get_rect(topleft=(x, y))
        self.screen.blit(image, rect)

    def picture_rect(self):
        """Fit the game picture inside the window at its original proportions."""
        window = pygame.display.get_surface()
        picture = self.screen.get_rect().fit(window.get_rect())
        picture.width = max(1, picture.width)
        picture.height = max(1, picture.height)
        picture.center = window.get_rect().center
        return picture

    def mouse_on_picture(self, window_position):
        """Turn a window click into a position on the original game picture."""
        picture = self.picture_rect()
        if not picture.collidepoint(window_position):
            return (-1, -1)
        x, y = window_position
        game_x = (x - picture.left) * self.screen.get_width() // picture.width
        game_y = (y - picture.top) * self.screen.get_height() // picture.height
        return (game_x, game_y)

    def button(self, label, rect, action=None, size=24, phone_label=None):
        rect = pygame.Rect(rect)
        mouse_position = self.mouse_on_picture(pygame.mouse.get_pos())
        hovered = action is not None and rect.collidepoint(mouse_position)
        color = UI_COLORS["Button Hover"] if hovered else UI_COLORS["Button"]
        if action is None:
            color = UI_COLORS["Disabled Button"]
        pygame.draw.rect(self.screen, color, rect, border_radius=9)
        if self.phone_active and self.state in ("result", "regional_result"):
            detail_count = len(self.phone_details)
        self.text(label, rect.centerx, rect.centery - size // 3, size,
                  CREAM if action else UI_COLORS["Disabled Text"], center=True)
        if self.phone_active and self.state in ("result", "regional_result"):
            del self.phone_details[detail_count:]
        if self.phone_active and self.state in ("menu", "modes", "players", "adventure", "result", "regional_result", "shop", "map", "help"):
            self.phone_options.append((phone_label or label, rect.center, action is not None))
        if action:
            self.buttons.append((rect, action))

    def header(self, title, subtitle):
        self.text(title, 400, 30, 42, center=True)
        self.text(subtitle, 400, 79, 24, GOLD, center=True)

    def draw_menu(self):
        """Keep the main menu focused on six primary actions."""
        self.text(GAME_TITLE, 400, 35, 58, center=True)
        self.button("? How to Play", (625, 28, 150, 39), self.open_help, 20)
        self.text("A cozy woodland adventure", 400, 91, 24, GOLD, center=True)
        draw_bear(self.screen, (400, 174), self.saved["equipped_accessory"], self.saved["selected_bear"])
        self.button("PLAY", (240, 230, 320, 60), lambda: self.show("modes"), 42)
        for index, (label, screen) in enumerate((
            ("World Map", "map"), ("Berry Shop", "shop"),
            ("My Adventure", "adventure"), ("Settings", "settings"),
        )):
            self.button(label, (240, 302 + index * 53, 320, 45),
                        lambda screen=screen: self.show(screen), 30)
        self.button("Exit Game", (240, 514, 320, 45), self.exit_game, 30)
        self.text(f"Playing as {self.player_name} | {self.saved['coins']:,} Berry Coins", 400, 583, 24, GOLD, center=True)

    def exit_game(self):
        self.save()
        self.running = False

    def draw_modes(self):
        self.header("Play", "Choose your adventure")
        unlocked = len(self.saved["completed_levels"]) == len(LEVELS)
        modes = [
            ("Adventure Mode", "Continue the 100-level campaign", self.resume_adventure),
            ("Endless Mode", f"Best: {self.saved['endless_best']:,}" if unlocked else "Clear all 100 levels to unlock", self.begin_endless if unlocked else None),
            ("Relaxation Mode", "No timer or hazards. Enjoy the meadow.", lambda: self.begin_mode("relaxation")),
            ("Speed Run", f"30 seconds | Best: {self.saved['speed_best']:,}", lambda: self.begin_mode("speed")),
            ("Survival Mode", f"Survive the storm | Best: {self.saved['survival_seconds']:.2f}s", lambda: self.begin_mode("survival")),
        ]
        for i, (name, detail, action) in enumerate(modes):
            y = 124 + i * 80
            self.button(name, (120, y, 560, 43), action, 30)
            self.text(detail, 400, y + 48, 20, GOLD, center=True)
        self.button("Back", (300, 550, 200, 46), lambda: self.show("menu"))

    def draw_adventure(self):
        if self.owner_can_test():
            self.button("Dev tools · hehe", (600, 540, 170, 52), self.toggle_dev)
        self.header("My Adventure", f"Playing as {self.player_name}")
        for index, (label, screen) in enumerate((("Player Profiles", "players"),
                ("Local Leaderboard", "leaderboard"), ("Achievements", "achievements"),
                ("Statistics", "statistics"))):
            self.button(label, (210, 145 + index * 85, 380, 62), lambda screen=screen: self.show(screen), 30)
        self.button("Global Scoreboard", (210, 463, 380, 62), self.open_global_scores, 30)
        self.button("Back", (300, 550, 200, 46), lambda: self.show("menu"))

    def open_global_scores(self):
        board = getattr(window, "berryScores", None)
        if board:
            catalog = {"regions": [row[0] for row in REGIONS], "levels": [row[0] for row in LEVELS],
                       "scores": self.saved["best_scores"], "initial": "speed"}
            if self.state == "result" and self.mode == "adventure":
                catalog["initial"] = f"level-{self.level}"
            elif self.state == "regional_result":
                catalog["initial"] = f"region-{region_for(self.saved['regional_result']['level']) + 1}"
            board.open(self.player_name, self.dev_backup is None and self.saving, json.dumps(catalog))

    def draw_statistics(self):
        self.header("Statistics", self.player_name)
        stats = [("Levels cleared", f"{len(self.saved['completed_levels'])} / {len(LEVELS)}"),
                 ("Stars earned", f"{sum(self.saved['stars'].values())} / {len(LEVELS)*3}"),
                 ("Best level score", f"{self.saved['high_score']:,}"),
                 ("Endless best", f"{self.saved['endless_best']:,}"),
                 ("Berry Coins", f"{self.saved['coins']:,}"),
                 ("Bears owned", f"{len(self.saved['owned_bears'])} / {len(CHARACTERS)}"),
                 ("Achievements", f"{len(self.saved['achievements'])} / {len(REGIONS)}")]
        for i, (label, value) in enumerate(stats):
            y = 124 + i * 57
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (70, y, 660, 49), border_radius=9)
            self.text(label, 88, y + 12, 24)
            self.text(value, 625, y + 12, 24, GOLD, center=True)
        self.button("Back", (300, 550, 200, 46), lambda: self.show("adventure"))

    # DISPLAY SETTINGS AND DEVELOPER TOOLS
    def apply_display(self):
        pygame.display.set_mode((WIDTH, HEIGHT))

    def display_cycle(self, key, options):
        value = self.saved[key]
        if key == "window_size":
            value = tuple(value)
        value = options[(options.index(value)+1) % len(options)] if value in options else options[0]
        self.saved[key] = list(value) if key == "window_size" else value
        if key in ("display_mode", "window_size"):
            self.apply_display()
        self.save()

    def toggle_fullscreen(self):
        window.toggleGameFullscreen()

    def reset_display(self):
        for key in ("display_mode", "window_size", "graphics_quality", "fps_limit"):
            self.saved[key] = new_save()[key]
        self.apply_display()
        self.save()

    def resume_focus(self):
        self.focus_paused = False
        self.clock.tick()

    def draw_display(self):
        self.header("Display Settings", "The game fits your browser window")
        rows = [("Graphics Quality: " + self.saved["graphics_quality"], "graphics_quality", QUALITY_MODES),
                (f"Frame Rate: {self.saved['fps_limit']} FPS", "fps_limit", FPS_LIMITS)]
        for i, (label, key, options) in enumerate(rows):
            action = lambda k=key,o=options: self.display_cycle(k,o)
            if key == "window_size" and self.saved["display_mode"] != "Windowed":
                action = None
            self.button(label,(170,130+i*75,460,55),action,30)
        self.button("Toggle Fullscreen",(170,310,460,55),self.toggle_fullscreen,30)
        self.text(self.display_notice,400,465,20,GOLD,center=True)
        self.button("Restore Defaults",(225,500,350,45),self.reset_display)
        self.button("Back",(300,565,200,45),lambda:self.show("settings"))

    def owner_can_test(self):
        account = getattr(window, "bearAccount", None)
        return bool(account and account.isOwner)

    def toggle_dev(self):
        if not self.owner_can_test():
            return
        if self.dev_backup is None:
            # Swap the entire profile collection. No developer save reaches disk.
            self.dev_backup = (self.profiles, self.player_name, self.session_score)
            self.profiles = {"Developer Test": copy.deepcopy(self.saved)}
            self.player_name = "Developer Test"
            self.saved = self.profiles[self.player_name]
            self.saved["pending_shop"] = 0
            self.saved["regional_result"] = None
            self.session_score = 0
            self.dev_level = self.level
            self.show("menu")
        self.dev_open = not self.dev_open
        self.buttons.clear()

    def reset_dev(self):
        self.dev_god = self.dev_time = self.dev_freeze = self.dev_hitboxes = self.dev_stats = False
        self.dev_speed = 1
        self.dev_weather = None
        if hasattr(self,"dev_fox"):
            self.dev_fox = False

    def exit_dev(self):
        self.reset_dev()
        self.profiles, self.player_name, self.session_score = self.dev_backup
        self.saved = self.profiles[self.player_name]
        self.dev_backup = None
        self.dev_open = False
        self.focus_paused = False
        self.apply_display()
        self.show("menu")

    def dev_load(self):
        self.saved["pending_shop"] = 0
        self.saved["regional_result"] = None
        self.saved["unlocked_level"] = max(self.dev_level,self.saved["unlocked_level"])
        self.start_level(self.dev_level)
        self.dev_open = False

    def dev_change_level(self, amount):
        self.dev_level = max(1,min(100,self.dev_level+amount))

    def dev_toggle(self, key):
        setattr(self,key,not getattr(self,key))

    def dev_complete(self):
        if self.state == "play":
            self.score = max(self.score,self.target)
            self.finish(True)
            self.dev_open = False

    def dev_finale(self):
        if self.state == "play" and self.finale:
            self.mode_berries = max(self.mode_berries, self.finale[2])
            self.finale_rich = max(self.finale_rich,self.finale[2])
            self.finale_combo = max(self.finale_combo,self.finale[2])
            self.finale_magic = max(self.finale_magic,self.finale[2])
            self.finale_types.update(range(5))
            if self.finale[1] == "time":
                self.mode_elapsed = max(self.mode_elapsed,self.finale[2])

    def dev_spawn(self, kind):
        if self.state != "play":
            return
        point = pygame.Vector2(self.field.center)
        for _ in range(100):
            point = pygame.Vector2(random.randint(55,745),random.randint(180,560))
            if point.distance_to(self.position)>90 and not any(rect.inflate(40,40).collidepoint(point) for rect in self.obstacles):
                break
        else:
            return
        if isinstance(kind,str) and kind.startswith("activate:"):
            self.activate_magic(kind.split(":",1)[1],self.position.copy())
        elif kind in MAGIC_BERRIES:
            self.magic_berry = (point,kind,MAGIC_LIFETIME)
        elif kind == "fox":
            self.dev_fox = True
            self.competitor = point
        else:
            index = SPOILED_BERRY if kind == "curse" else kind
            self.berries.append((point,index))
            self.berry_age[id(point)] = 0
            if kind == "curse":
                self.cursed_berries[id(point)] = CURSED_BERRY_WARNING

    def dev_clear(self):
        self.berries.clear()
        self.berry_age.clear()
        self.cursed_berries.clear()
        self.magic_berry = None

    def dev_shortcut(self,key):
        actions = {pygame.K_F2:lambda:self.dev_toggle("dev_god"), pygame.K_F3:lambda:self.dev_toggle("dev_time"),
                   pygame.K_F4:self.dev_complete, pygame.K_F5:lambda:self.dev_spawn(random.choice(list(MAGIC_BERRIES))),
                   pygame.K_F6:lambda:self.dev_spawn("curse"), pygame.K_F7:lambda:setattr(self,"hearts",self.initial_hearts) if self.state=="play" else None,
                   pygame.K_F8:lambda:self.dev_coins(1000), pygame.K_F9:lambda:self.dev_toggle("dev_hitboxes"),
                   pygame.K_F10:lambda:self.dev_toggle("dev_stats")}
        if key in actions:
            actions[key]()
            return True
        return False

    def dev_coins(self, amount):
        self.saved["coins"] += amount

    def dev_shop(self):
        self.saved["pending_shop"] = 0
        self.saved["regional_result"] = None
        self.show("shop")
        self.dev_open = False

    def draw_dev(self):
        self.buttons.clear()
        self.screen.fill("#171b24")
        self.header("Developer Console", "Temporary test profile - changes never saved")
        for i, tab in enumerate(("Player","Levels","Spawn","Debug")):
            self.button(tab,(30+i*190,105,180,36),lambda t=tab:setattr(self,"dev_tab",t))
        play = self.state == "play"
        def buttons(items):
            for i,(label,action) in enumerate(items):
                self.button(label,(35+(i%2)*370,170+(i//2)*46,350,40),action,24)
        if self.dev_tab == "Player":
            self.text(f"Test coins: {self.saved['coins']:,}",400,145,20,GOLD,center=True)
            buttons([(f"God Mode: {self.dev_god}",lambda:self.dev_toggle("dev_god")),
                     (f"Unlimited Time: {self.dev_time}",lambda:self.dev_toggle("dev_time")),
                     ("+1,000 coins",lambda:self.dev_coins(1000)),("+10,000 coins",lambda:self.dev_coins(10000)),
                     ("+500 points",lambda:setattr(self,"score",self.score+500) if play else None),
                     ("+5,000 points",lambda:setattr(self,"score",self.score+5000) if play else None),
                     ("Restore health",lambda:setattr(self,"hearts",self.initial_hearts) if play else None),
                     ("Unlock all bears",lambda:self.saved.update(owned_bears=[row[0] for row in CHARACTERS])),
                     ("Unlock accessories",lambda:self.saved.update(accessories=[row[0] for row in ACCESSORIES])),
                     ("Max upgrades (next round)",lambda:self.saved.update(upgrades=[row[0] for row in UPGRADES]))])
        elif self.dev_tab == "Levels":
            self.text(f"Selected level: {self.dev_level}",400,145,24,GOLD,center=True)
            buttons([("-1",lambda:self.dev_change_level(-1)),("+1",lambda:self.dev_change_level(1)),
                     ("-10",lambda:self.dev_change_level(-10)),("+10",lambda:self.dev_change_level(10)),
                     ("Load selected level",self.dev_load),("Unlock all levels",lambda:self.saved.update(unlocked_level=100)),
                     ("Instant win",self.dev_complete if play else None),("Complete finale objective",self.dev_finale if play else None),
                     ("Open test shop",self.dev_shop)])
        elif self.dev_tab == "Spawn":
            items = [(row[0],lambda k=i:self.dev_spawn(k)) for i,row in enumerate(BERRIES)]
            items += [("Cursed berry",lambda:self.dev_spawn("curse")),("Sneaky Fox",lambda:self.dev_spawn("fox"))]
            items += [(name+" Berry",lambda k=name:self.dev_spawn(k)) for name in MAGIC_BERRIES]
            items += [("Clear berries",self.dev_clear), ("Activate random magic",lambda:self.dev_spawn("activate:"+random.choice(list(MAGIC_BERRIES))))]
            buttons([(label,action if play else None) for label,action in items])
        else:
            buttons([(f"Freeze enemies: {self.dev_freeze}",lambda:self.dev_toggle("dev_freeze")),
                     (f"Hitboxes: {self.dev_hitboxes}",lambda:self.dev_toggle("dev_hitboxes")),
                     (f"FPS overlay: {self.dev_stats}",lambda:self.dev_toggle("dev_stats")),
                     (f"Speed: {self.dev_speed}x",lambda:setattr(self,"dev_speed",(.5,1,2,5)[((.5,1,2,5).index(self.dev_speed)+1)%4])),
                     ("Reset tools",self.reset_dev),
                     ("Weather: " + {None:"Auto",0:"Clear",1:"Leaves",2:"Snow",6:"Rain",4:"Aurora"}[self.dev_weather],
                      lambda:setattr(self,"dev_weather",(None,0,1,2,6,4)[((None,0,1,2,6,4).index(self.dev_weather)+1)%6]))])
            self.text(f"FPS: {self.clock.get_fps():.1f} | Window: {pygame.display.get_surface().get_size()}",400,350,24,GOLD,center=True)
            if play:
                self.text(f"Berries: {len(self.berries)} | Cursed: {len(self.cursed_berries)} | Particles: {len(self.particles)}",400,390,24,center=True)
        self.button("Close console",(35,570,350,45),lambda:setattr(self,"dev_open",False))
        self.button("Exit test profile",(415,570,350,45),self.exit_dev)

    def draw_settings(self):
        self.header("Settings", "Make the adventure your own")
        difficulty = DIFFICULTIES[self.saved["difficulty"]][0]
        self.button("Audio", (190, 140, 420, 62), lambda: self.show("audio"), 30)
        self.button(f"Controls: {self.saved['controls']}", (190, 224, 420, 62), self.cycle_controls, 30)
        self.button(f"Difficulty: {difficulty}", (190, 308, 420, 62), self.cycle_difficulty, 30)
        self.button(f"Timer display: {self.saved['timer_display']}", (190, 392, 420, 62),
                    self.cycle_timer_display, 30)
        self.button("Display Settings", (190, 465, 420, 55), lambda: self.show("display"), 30)
        self.button("Back", (300, 550, 200, 46), lambda: self.show("menu"))

    def open_help(self):
        self.help_tab = "Controls"
        self.show("help")

    def select_help_tab(self, tab):
        self.help_tab = tab
        self.buttons.clear()

    def draw_help(self):
        self.header("How to Play", "Your woodland adventure guide")
        for index, tab in enumerate(("Controls", "Berries", "Magic", "Hazards")):
            self.button(tab, (40+index*182, 112, 174, 44),
                        lambda tab=tab: self.select_help_tab(tab))
            if self.help_tab == tab:
                pygame.draw.rect(self.screen, GOLD, (40+index*182,112,174,44), 2, border_radius=9)
        rows = []
        if self.help_tab == "Controls":
            rows = [("Mouse", "Move your cursor inside the field to guide your bear."),
                    ("Keyboard", "Use WASD or the arrow keys."),
                    ("Hybrid", "Keyboard takes priority; otherwise the bear follows the cursor."),
                    ("Level goals", "Reach the score target before time expires."),
                    ("Regional finales", "Every tenth level also requires a special objective."),
                    ("Progress", "Earn coins, unlock levels and visit the shop after each region.")]
        elif self.help_tab == "Hazards":
            rows = [("Sneaky Fox", "Steals fresh berries in the jungle and final region."),
                    ("Ice", "Slippery movement in Frozen Mountains."),
                    ("Lightning and timed hazards", "Move away from warning circles before they strike."),
                    ("Obstacles and lava", "Navigate around blocked ground."),
                    ("Darkness", "Visibility is reduced in certain regions."),
                    ("Spoiled berries", "Never expire; lose points and sometimes a heart."),
                    ("Cursed berries", "Purple spoiled berries warn, then chase. Frozen stops them.")]
        elif self.help_tab == "Berries":
            rows = [(name, f"{points:+} points") for name, _, points, _ in BERRIES]
        else:
            rows = [(kind+" Berry", f"Level {level}: {description}")
                    for kind, (_, level, _, description) in MAGIC_BERRIES.items()]
        if self.phone_active:
            if self.help_tab == "Controls":
                rows = [("Touch", "Tap a berry or drag your finger to guide your bear."),
                        ("Pause", "In portrait, tap Pause to take a break.")] + rows[3:]
            self.phone_details.extend([name, description] for name, description in rows)
        for index, (name, description) in enumerate(rows):
            y = 166 + index*54 if self.help_tab in ("Hazards", "Controls") else 170 + index*60
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40,y,720,53), border_radius=9)
            x = 57
            if self.help_tab == "Berries":
                draw_berry(self.screen, (70,y+26), index)
                x = 100
            elif self.help_tab == "Magic":
                draw_magic_berry(self.screen, (70,y+26), list(MAGIC_BERRIES)[index])
                x = 100
            self.text(name, x, y+5, 24, GOLD)
            self.text(description, x, y+28, 20)
        self.button("Back to main menu", (280, 550, 240, 46), lambda: self.show("menu"))

    def choose_bear(self, row):
        """Purchase an unlocked character, or select an owned one."""
        name, cost, required, _, ability = row
        if name not in self.saved["owned_bears"]:
            if self.saved["unlocked_level"] < required or self.saved["coins"] < cost:
                return
            self.saved["coins"] -= cost
            self.saved["owned_bears"].append(name)
        self.saved["selected_bear"] = name
        self.save()

    def draw_bears(self):
        for index, row in enumerate(CHARACTERS):
            name, cost, required, _, ability = row
            x = 30 + (index % 3) * 250
            y = 170 + (index // 3) * 175
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (x, y, 240, 166), border_radius=12)
            self.text(name, x + 120, y + 11, 30, GOLD, center=True)
            draw_bear(self.screen, (x + 120, y + 64), self.saved["equipped_accessory"], name)
            self.text(ability, x + 120, y + 99, 20, center=True)
            action = None
            if name == self.saved["selected_bear"]:
                label = "Selected"
            elif name in self.saved["owned_bears"]:
                label = "Select"
                action = lambda row=row: self.choose_bear(row)
            elif self.saved["unlocked_level"] < required:
                label = f"Unlock level {required}"
            else:
                label = f"Buy: {cost:,} coins"
                if self.saved["coins"] >= cost:
                    action = lambda row=row: self.choose_bear(row)
            self.button(label, (x + 14, y + 124, 212, 34), action, 20, phone_label=f"{name}\n{ability}\n{label}")

    def change_volume(self, key, amount):
        self.saved[key] = max(0, min(100, self.saved[key] + amount))
        if key == "effects_volume":
            self.audio.play(0, self.saved)
        self.save()

    def reset_audio(self):
        self.saved.update(music=True, sound=True, music_volume=40,
                          effects_volume=70, ambient_volume=25)
        self.save()

    def draw_audio(self):
        self.header("Audio Settings", "Customize your woodland soundtrack")
        for index, (label, key, toggle) in enumerate((
            ("Music", "music_volume", "music"),
            ("Sound effects", "effects_volume", "sound"),
            ("Environmental sounds", "ambient_volume", None),
        )):
            y = 140 + index * 115
            self.text(label, 55, y, 30)
            value = self.saved[key]
            self.text(f"{value}%", 640, y, 30, GOLD)
            pygame.draw.rect(self.screen, UI_COLORS["Progress Track"], (145, y+48, 480, 16), border_radius=8)
            pygame.draw.rect(self.screen, GOLD, (145, y+48, int(480*value/100), 16), border_radius=8)
            self.button("-", (55, y+35, 70, 44), lambda key=key: self.change_volume(key, -5))
            self.button("+", (645, y+35, 70, 44), lambda key=key: self.change_volume(key, 5))
            if toggle:
                self.button("On" if self.saved[toggle] else "Off", (490, y-7, 110, 34),
                            lambda toggle=toggle: self.toggle_audio(toggle), 20)
        self.button("Restore defaults", (55, 530, 220, 46), self.reset_audio)
        self.button("Back", (525, 530, 220, 46), lambda: self.show("settings"))
        if self.audio.channel is None:
            self.text("Audio device unavailable; preferences will still be saved.", 400, 585, 20, GOLD, center=True)

    def draw_player_pages(self, attribute):
        page = getattr(self, attribute)
        self.button("Previous", (40, 548, 130, 43),
                    (lambda: self.page_players(attribute, -1)) if page > 0 else None)
        self.button("Next", (181, 548, 130, 43),
                    (lambda: self.page_players(attribute, 1))
                    if (page + 1) * 5 < len(self.profiles) else None)
        if attribute == "player_page" and self.selecting_startup_player:
            self.button("Exit Game", (610, 548, 150, 43), self.exit_game)
        else:
            self.button("Back", (610, 548, 150, 43), lambda: self.show("adventure"))

    def draw_players(self):
        if self.selecting_startup_player:
            self.header(GAME_TITLE, "Who's going on an adventure today?")
        else:
            self.header("Player Profiles", f"Playing as {self.player_name}")
        offset = self.player_page * 5
        for index, name in enumerate(list(self.profiles)[offset:offset + 5]):
            player = self.profiles[name]
            label = name
            if name == self.player_name:
                label += " (last played)" if self.selecting_startup_player else " (active)"
            y = 120 + index * 76
            width = 584 if self.selecting_startup_player else 465
            rect = pygame.Rect(108, y, width, 70)
            self.button("", rect, lambda name=name: self.switch_player(name),
                        phone_label=f"{label} · Level {player['unlocked_level']} · {player['coins']:,} coins")
            # Small portrait keeps the bear and its equipped accessory recognizable.
            portrait = pygame.Surface((80, 80), pygame.SRCALPHA)
            draw_bear(portrait, (40, 40), player["equipped_accessory"], player["selected_bear"])
            self.screen.blit(pygame.transform.smoothscale(portrait, (60, 60)), (116, y + 5))
            self.text(label, 185, y + 8, 24)
            self.text(f"Level {player['unlocked_level']} | {player['coins']:,} Berry Coins",
                      185, y + 36, 20, GOLD)
            if not self.selecting_startup_player:
                delete_action = None
                if self.dev_backup is None and self.saving and len(self.profiles) > 1:
                    delete_action = lambda name=name: self.confirm_delete_player(name)
                self.button("Delete", (585, y + 8, 107, 53), delete_action)
        self.button("New player", (349, 548, 145, 43), self.start_new_player)
        self.draw_player_pages("player_page")

    def draw_delete_player(self):
        self.header("Delete player?", self.player_to_delete)
        self.text("This permanently erases the player's progress and leaderboard score.",
                  400, 205, 24, center=True)
        self.button("Cancel", (199, 294, 190, 47), lambda: self.show("players"))
        self.button("Delete player", (411, 294, 190, 47), self.delete_player)

    def draw_new_player(self):
        self.header("New player", "Choose a name up to 20 characters")
        pygame.draw.rect(self.screen, UI_COLORS["Panel"], (150, 191, 500, 56), border_radius=10)
        self.text(self.new_name or "Type your name", 165, 206, 30)
        if self.name_error:
            self.text(self.name_error, 400, 266, 24, GOLD, center=True)
        self.button("Create player", (305, 311, 190, 47), self.create_player)
        self.button("Back", (305, 371, 190, 47), lambda: self.show("players"))

    def draw_leaderboard(self):
        self.header("Leaderboard", "Ranked by best score in a single level")
        self.text("Rank / Player", 55, 133)
        self.text("Best score", 435, 133)
        self.text("Levels cleared", 616, 133)
        offset = self.board_page * 5
        for index, name in enumerate(self.ranked_players()[offset:offset + 5]):
            y = 165 + index * 72
            player = self.profiles[name]
            color = GOLD if name == self.player_name else CREAM
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40, y, 720, 62), border_radius=10)
            self.text(f"{offset + index + 1}. {name}", 55, y + 15, 24, color)
            self.text(f"{player['high_score']:,}", 435, y + 15, 24, color)
            self.text(f"{len(player['completed_levels'])} / {len(LEVELS)}", 616, y + 15, 24, color)
        self.draw_player_pages("board_page")

    def turn_page(self, direction):
        page = max(0, min(len(REGIONS) * 2 - 1, self.page * 2 + self.map_half + direction))
        self.page, self.map_half = divmod(page, 2)

    def draw_stars(self, x, y, rating, radius=10):
        """Draw three stars without depending on emoji fonts."""
        for index in range(3):
            cx = x + index * (radius * 2 + 6)
            points = []
            for point in range(10):
                angle = math.pi * point / 5 - math.pi / 2
                r = radius if point % 2 == 0 else radius * 0.43
                points.append((round(cx + math.cos(angle) * r),
                               round(y + math.sin(angle) * r)))
            pygame.draw.polygon(self.screen, GOLD if index < rating else UI_COLORS["Disabled Button"], points)
            pygame.draw.polygon(self.screen, CREAM if index < rating else UI_COLORS["Disabled Text"], points, 1)

    def draw_map(self):
        """Fill the map panel with five evenly spaced, clickable level cards."""
        name, ground, trees, _ = REGIONS[self.page]
        self.header(name, f"Region {self.page + 1} of {len(REGIONS)}  |  Page {self.map_half + 1}/2  |  {self.saved['coins']:,} coins")
        pygame.draw.rect(self.screen, trees, (30, 115, 740, 430), border_radius=24)
        first = self.page * 10 + self.map_half * 5 + 1
        positions = [(85 + (i % 2) * 25, 170 + i * 80) for i in range(5)]
        pygame.draw.lines(self.screen, ground, False, positions, 10)
        _, tf, sf, _ = DIFFICULTIES[self.saved["difficulty"]]
        owned = self.saved["upgrades"]
        bonus = 20 if "Magical Hourglass" in owned else (10 if "Extra Time" in owned else 0)
        mouse = self.mouse_on_picture(pygame.mouse.get_pos())
        for level, (x, y) in zip(range(first, first + 5), positions):
            name, target, seconds = LEVELS[level - 1]
            unlocked = level <= self.saved["unlocked_level"]
            action = (lambda level=level: self.start_level(level)) if unlocked else None
            mobile_name = FINALES[level][0] if level in FINALES else name
            goal = f"{round(target * sf):,} pts · {math.ceil(seconds * tf + bonus)}s"
            if level in FINALES:
                goal += f" · {FINALES[level][3]}: {FINALES[level][2]}"
            status = f"Best {self.saved['best_scores'].get(str(level), 0):,} · {self.saved['stars'].get(str(level), 0)}/3 stars" if unlocked else "Locked"
            self.button(str(level), (x - 25, y - 26, 50, 52), action, 30,
                        phone_label=f"{level}. {mobile_name}\n{goal}\n{status}")
            card = pygame.Rect(155, y - 33, 585, 66)
            color = UI_COLORS["Button Hover"] if unlocked and card.collidepoint(mouse) else UI_COLORS["Panel"]
            if not unlocked:
                color = UI_COLORS["Disabled Button"]
            pygame.draw.rect(self.screen, color, card, border_radius=11)
            if action:
                self.buttons.append((card, action))
            title_color = CREAM if unlocked else UI_COLORS["Disabled Text"]
            if level in FINALES:
                name = "Finale: " + FINALES[level][0]
                title_color = GOLD if unlocked else title_color
            self.text(name, 173, y - 25, 30 if self.fonts[30].size(name)[0] <= 375 else 24, title_color)
            self.text(f"{round(target * sf):,} points  |  {math.ceil(seconds * tf + bonus)}s", 173, y + 7, 20, title_color)
            best = self.saved["best_scores"].get(str(level), 0)
            if unlocked:
                self.text(f"Best: {best:,}", 645, y - 24, 20, center=True)
                self.draw_stars(619, y + 15, self.saved["stars"].get(str(level), 0))
                record = self.saved["best_times"].get(str(level))
                if record is not None:
                    self.text(f"Fastest: {record:.2f}s", 410, y + 7, 20, GOLD)
            else:
                self.text("Locked", 645, y - 10, 24, UI_COLORS["Disabled Text"], center=True)
        page = self.page * 2 + self.map_half
        self.button("Previous", (30, 565, 140, 48), (lambda: self.turn_page(-1)) if page else None)
        self.button("Next page", (180, 565, 140, 48), (lambda: self.turn_page(1)) if page < len(REGIONS)*2-1 else None)
        self.button("Shop", (330, 565, 135, 48), lambda: self.show("shop"))
        self.button("Main menu", (475, 565, 140, 48), lambda: self.show("menu"))
        self.button("Play next", (625, 565, 145, 48), self.resume_adventure)


    def draw_shop(self):
        pending = self.saved["pending_shop"]
        title = "Region complete! - Berry Shop" if pending else "Berry Shop"
        self.header(title, f"{self.saved['coins']:,} Berry Coins")
        for index, department in enumerate(("Upgrades", "Bears", "Accessories")):
            label = department + (" *" if self.shop_department == department else "")
            self.button(label, (40 + index * 245, 108, 230, 46),
                        lambda department=department: self.select_department(department), 24)
        if self.shop_department == "Bears":
            self.draw_bears()
        else:
            self.draw_shop_items()
        if pending:
            label = "View Level Results"
            self.button(label, (455, 565, 305, 43), self.leave_region_shop)
            self.text("Purchases are optional.", 40, 578, 20, GOLD)
            if pending in FINALES:
                self.text(FINALES[pending][0] + " complete!", 400, 95, 20, GOLD, center=True)
        else:
            target = self.shop_return if self.shop_return in ("map", "result", "menu") else "menu"
            self.button("Back", (40, 565, 150, 43), lambda: self.show(target))
            self.button("Main menu", (610, 565, 150, 43), lambda: self.show("menu"))

    def draw_shop_items(self):
        accessory = self.shop_department == "Accessories"
        catalog = ACCESSORIES if accessory else UPGRADES
        pages = math.ceil(len(catalog) / 4)
        self.button("Previous", (40, 164, 150, 35), (lambda: self.select_shop_page(self.shop_page - 1)) if self.shop_page > 0 else None, 20)
        self.text(f"Page {self.shop_page + 1} / {pages}", 400, 172, 24, center=True)
        self.button("Next", (610, 164, 150, 35), (lambda: self.select_shop_page(self.shop_page + 1)) if self.shop_page < pages - 1 else None, 20)
        items = catalog[self.shop_page * 4:self.shop_page * 4 + 4]
        owned = self.saved["accessories" if accessory else "upgrades"]
        for index, item in enumerate(items):
            name, price, required, description = item
            y = 211 + index * 80
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40, y, 720, 72), border_radius=10)
            self.text(name, 57, y + 8, 30)
            self.text(description, 57, y + 40, 20)
            action = None
            if name in owned:
                label = "Owned"
                if accessory:
                    label = "Remove" if self.saved["equipped_accessory"] == name else "Equip"
                    action = lambda item=item: self.buy_or_equip(item, True)
            elif name in REGION_SCARVES and required not in self.saved["completed_levels"]:
                label = f"Clear level {required}"
            elif required > self.saved["unlocked_level"]:
                label = f"Level {required} | {price:,} coins"
            else:
                label = f"Buy for {price:,} coins"
                if self.saved["coins"] >= price:
                    action = lambda item=item: self.buy_or_equip(item, accessory)
            self.button(label, (520, y + 13, 221, 46), action, 20,
                        phone_label=f"{name}\n{description}\n{label}")
        if accessory:
            self.text(f"Equipped: {self.saved['equipped_accessory'] or 'None'}", 40, 540, 20, GOLD)
        else:
            self.text("Your strongest basket and fastest paws apply automatically.", 40, 540, 20, GOLD)

    def select_department(self, department):
        if department != self.shop_department:
            self.shop_department = department
            self.shop_page = 0
        self.buttons.clear()

    def select_shop_page(self, page):
        self.shop_page = page
        self.buttons.clear()

    def draw_achievements(self):
        self.header("Achievements", f"{len(self.saved['achievements'])} of {len(REGIONS)} earned")
        offset = self.achievement_page * 5
        for index, region in enumerate(REGIONS[offset:offset + 5], offset):
            y = 127 + (index - offset) * 82
            earned = region[3] in self.saved["achievements"]
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40, y, 720, 70), border_radius=10)
            self.text(region[3], 57, y + 8, 30, GOLD if earned else CREAM)
            self.text("Earned" if earned else f"Complete level {REGION_ENDS[index]}", 57, y + 40, 20)
        self.button("Previous", (40, 552, 150, 43), (lambda: self.change_achievement_page(-1)) if self.achievement_page > 0 else None)
        self.button("Next", (200, 552, 150, 43), (lambda: self.change_achievement_page(1)) if self.achievement_page < (len(REGIONS)-1)//5 else None)
        self.button("Back", (610, 552, 150, 43), lambda: self.show("adventure"))

    def change_achievement_page(self, direction):
        self.achievement_page = max(0, min((len(REGIONS)-1)//5, self.achievement_page + direction))


    def draw_play(self):
        self.screen.blit(self.scene, (0, 0))
        self.draw_weather()
        self.draw_trails()
        for obstacle in self.obstacles:
            pygame.draw.rect(self.screen, "#594638" if self.page != 7 else "#e65c36", obstacle, border_radius=12)
            pygame.draw.rect(self.screen, GOLD if self.page == 7 else INK, obstacle, 2, border_radius=12)
        if self.hazard is not None:
            center, warning = self.hazard
            pygame.draw.circle(self.screen, "#ffe36b", center, 65, 4)
            pygame.draw.circle(self.screen, "#ff8778", center, int(65 * warning / 1.3), 2)
        if self.page in (5, 9) or self.dev_fox:
            draw_fox(self.screen, self.competitor, self.fox_facing,
                     self.fox_walk, self.fox_stolen)
            if self.fox_escape > 0:
                self.text("Sneaky Fox!", self.competitor.x,
                          max(self.field.top, self.competitor.y-55), 20, GOLD, center=True)
        for position, kind in self.berries:
            if id(position) in self.cursed_berries:
                x, y = int(position.x), int(position.y)
                warning = self.cursed_berries[id(position)]
                radius = 20 + int(3 * math.sin(self.animation_time * 8))
                color = "#a8e9ff" if self.magic_effects["Frozen"] else "#d5a5ef"
                pygame.draw.circle(self.screen, color, (x, y), radius, 2)
                draw_berry(self.screen, position, kind)
                pygame.draw.line(self.screen, "#ff7777", (x-8,y-5), (x-2,y-2), 3)
                pygame.draw.line(self.screen, "#ff7777", (x+8,y-5), (x+2,y-2), 3)
                if warning < CURSED_BERRY_WARNING and warning > 0:
                    self.text("!", x, y-37, 24, color, center=True)
            else:
                draw_berry(self.screen, position, kind)
        if self.magic_berry is not None:
            position, kind, lifetime = self.magic_berry
            draw_magic_berry(self.screen, position, kind, self.animation_time)
        if self.magic_effects["Magnet"]:
            pygame.draw.circle(self.screen, MAGIC_BERRIES["Magnet"][0], self.position, 48, 2)
        draw_bear(self.screen, self.position, self.saved["equipped_accessory"],
                  self.saved["selected_bear"], self.walk_phase)
        self.draw_particles()
        if self.dev_hitboxes:
            pygame.draw.circle(self.screen, "#a3e8a1", self.position, 30, 1)
            for point, kind in self.berries:
                pygame.draw.circle(self.screen, "#ff8778", point, 12, 1)
            for obstacle in self.obstacles:
                pygame.draw.rect(self.screen, "#ff8778", obstacle.inflate(34,34), 1)
        for position, value, age in self.messages:
            points_color = UI_COLORS["Warning"] if value < 0 else GOLD
            self.text(f"{value:+}", position.x, position.y - 30 - age * 38,
                      24, points_color, center=True)
        if self.page in (4, 9):
            shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
            shade.fill((12, 15, 35, 150))
            radius = 220 if "Explorer Lantern" in self.saved["upgrades"] else 125
            pygame.draw.circle(shade, (0, 0, 0, 0), self.position, radius)
            self.screen.blit(shade, self.field.topleft, self.field)
        labels = {"relaxation": "Relaxation Mode", "speed": "Speed Run", "survival": "Survival Mode"}
        label = labels.get(self.mode, f"Endless round {self.endless_round}" if self.endless else f"{self.level}. {LEVELS[self.level - 1][0]}")
        if self.portrait:
            self.draw_portrait_hud(label)
            return
        self.text(label, 22, 13, 30 if self.fonts[30].size(label)[0] <= 365 else 24)
        self.text(f"Combo: {self.combo}" if self.mode in ("relaxation", "speed") else f"Hearts: {self.hearts}  |  Combo: {self.combo}", 410, 17, 20, GOLD)
        self.text(f"{self.score:,} points" if self.mode in labels else f"{self.score:,} / {self.target:,} points", 22, 50)
        self.text(f"+{self.round_coins} coins", 299, 50, 24, GOLD)
        self.button("Finish" if self.mode in labels else "World map", (670, 24, 110, 40), lambda: self.finish(False, True), 20)
        # Gold score progress is separate from the colored time-remaining bar.
        if self.mode in ("adventure", "endless"):
            self.text("Goal", 22, 79, 20, GOLD)
            self.draw_hud_bar(72, 83, 706, self.score / self.target, GOLD)
        self.draw_timer_display()
        if self.finale:
            _, _, required, objective = self.finale
            progress = min(required, self.finale_progress())
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (18, 590, 764, 30), border_radius=7)
            self.text(f"FINALE: {objective}  {progress}/{required}", 30, 596, 20,
                      "#96d48a" if progress >= required else GOLD)
            self.text("Goal complete!" if progress >= required else "Score + objective required",
                      565, 596, 20, CREAM)
        # Power-up countdowns sit over the top edge of the playing field.
        for index, (kind, remaining) in enumerate((item for item in self.magic_effects.items() if item[1] > 0)):
            x = 30 + index*184
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (x,116,174,39), border_radius=7)
            label = "Rainbow x2" if kind == "Rainbow" else kind
            self.text(f"{label}  {math.ceil(remaining)}s", x+8, 120, 20, CREAM)
            pygame.draw.rect(self.screen, UI_COLORS["Progress Track"], (x+8,144,158,5), border_radius=2)
            pygame.draw.rect(self.screen, MAGIC_BERRIES[kind][0],
                             (x+8,144,int(158*remaining/MAGIC_BERRIES[kind][2]),5), border_radius=2)
        if self.cursed_notice > 0:
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (220,195,360,30), border_radius=8)
            self.text("Cursed berries may chase you!", 400, 199, 24, "#d5a5ef", center=True)
        if self.magic_notice_timer > 0:
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (235,162,330,28), border_radius=8)
            self.text(self.magic_notice, 400, 167, 20, GOLD, center=True)

    def draw_hud_bar(self, x, y, width, fraction, color):
        """Draw a labeled HUD bar's track and clamped fill."""
        pygame.draw.rect(self.screen, UI_COLORS["Progress Track"],
                         (x, y, width, 9), border_radius=4)
        filled = int(width * max(0, min(1, fraction)))
        if filled:
            pygame.draw.rect(self.screen, color, (x, y, filled, 9), border_radius=4)

    def draw_timer_display(self):
        """Display the selected timer style without changing the actual timer."""
        if self.mode == "relaxation":
            self.text("No timer", 575, 49, 24)
            return
        if self.mode == "survival":
            self.text(f"{int(self.mode_elapsed)}s elapsed", 520, 49, 24)
            return

        style = self.saved["timer_display"]
        fraction = self.remaining / max(1, self.timer_bar_capacity)
        if self.remaining <= 10:
            color = UI_COLORS["Warning"]
        elif fraction <= 0.35:
            color = GOLD
        else:
            color = "#96d48a"
        if style in ("Both", "Countdown"):
            self.text(f"{math.ceil(self.remaining)}s", 575, 45, 42, color)
        if style in ("Both", "Bar"):
            self.text("Time", 22, 94, 20, color)
            self.draw_hud_bar(72, 98, 706, fraction, color)

    def draw_bonus_result(self):
        names = {"relaxation": "Relaxation Mode", "speed": "Speed Run", "survival": "Survival Mode"}
        self.header("Session complete!", names[self.mode])
        draw_bear(self.screen, (400,174), self.saved["equipped_accessory"], self.saved["selected_bear"])
        self.text(f"{self.score:,} points | +{self.round_coins} coins", 400, 234, 42, center=True)
        self.text(f"Berries collected: {self.mode_berries} | Time: {self.mode_elapsed:.2f}s", 400, 289, 24, center=True)
        if self.mode == "relaxation":
            record = f"Lifetime relaxation berries: {self.saved['relaxation_berries']:,}"
        elif self.mode == "speed":
            record = f"Speed Run best: {self.saved['speed_best']:,} points"
        else:
            record = f"Survival best: {self.saved['survival_seconds']:.2f}s | {self.saved['survival_best']:,} points"
        self.text(record, 400, 330, 24, GOLD, center=True)
        if self.mode == "speed":
            self.button("Global Scoreboard", (250, 358, 300, 48), self.open_global_scores)
        self.button("Play again", (260, 416, 280, 46), lambda: self.begin_mode(self.mode))
        self.button("Game modes", (260, 475, 280, 46), lambda: self.show("modes"))
        self.button("Main menu", (260, 534, 280, 46), lambda: self.show("menu"))

    def draw_regional_result(self):
        result = self.saved["regional_result"]
        level = result["level"]
        finale = FINALES[level]
        last = level == len(LEVELS)
        self.header("Adventure complete!" if last else "Region complete!",
                    f"Level {level} - {finale[0]}")
        def display(key, suffix="", precision=False):
            value = result.get(key)
            if value is None:
                return "Not recorded"
            return (f"{value:.2f}" if precision else f"{value:,}") + suffix
        stars = result.get("stars")
        if stars is not None:
            self.draw_stars(372, 130, stars, 11)
        fields = [("Final score", display("score")), ("Time remaining", display("remaining", "s", True)),
                  ("Level coins", display("coins")), ("Time taken", display("elapsed", "s", True)),
                  ("Regional bonus", display("bonus")), ("Fastest completion", display("best_time", "s", True))]
        for i, (label, value) in enumerate(fields):
            x, y = 60 + (i % 2) * 350, 155 + (i // 2) * 72
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (x, y, 330, 64), border_radius=10)
            self.text(label, x + 165, y + 15, 20, center=True)
            self.text(value, x + 165, y + 42, 30, GOLD, center=True)
        progress = result.get("progress")
        objective = f"{min(progress, finale[2])}/{finale[2]}" if progress is not None else "Completed"
        self.text(f"Finale: {finale[3]} - {objective}", 400, 390, 24, GOLD, center=True)
        self.text("Regional shop visited", 400, 420, 24, center=True)
        self.text("All regions completed!" if last else "Next region unlocked!", 400, 448, 24, GOLD, center=True)
        self.button("Finish adventure" if last else "Continue to next region", (220, 475, 360, 45),
                    lambda: self.leave_regional_result("menu" if last else "next"))
        self.button("Regional rankings", (595, 475, 183, 45), self.open_global_scores, 20)
        self.button("Replay level", (145, 540, 245, 45), lambda: self.leave_regional_result("replay"))
        self.button("World map", (410, 540, 245, 45), lambda: self.leave_regional_result("map"))

    def draw_result(self):
        if self.mode in ("relaxation", "speed", "survival"):
            self.draw_bonus_result()
            return
        title = "Adventure complete!" if len(self.saved["completed_levels"]) == len(LEVELS) and self.won and not self.endless else (
            "Level complete!" if self.won else ("Out of hearts!" if self.hearts <= 0 else "Time's up!")
        )
        self.header(title, self.finale[0] if self.finale else LEVELS[self.level - 1][0])
        draw_bear(self.screen, (400, 174), self.saved["equipped_accessory"], self.saved["selected_bear"])
        self.text(f"{self.score:,} points   |   +{self.round_coins} coins",
                  400, 234, 42, center=True)
        self.text((f"Endless best {self.saved['endless_best']:,}" if self.endless else
                   f"Level best {self.saved['best_scores'].get(str(self.level), 0):,}"
                   f"   |   Personal best {self.saved['high_score']:,}"),
                  400, 288, 24, center=True)
        self.text(f"Time remaining: {self.remaining:.2f}s  |  Time taken: {self.mode_elapsed:.2f}s",
                  400, 317, 24, center=True)
        if not self.endless:
            record = self.saved["best_times"].get(str(self.level))
            if record is not None:
                self.text(f"Fastest completion: {record:.2f}s", 400, 346, 24, GOLD, center=True)
        if self.won and not self.endless:
            self.draw_stars(372, 379, self.saved["stars"].get(str(self.level), 1), 11)
        if self.finale:
            self.text(f"Finale: {self.finale[3]} {min(self.finale[2], self.finale_progress())}/{self.finale[2]}",
                      400, 395, 20, GOLD, center=True)
        if self.achievement and not self.finale:
            self.text(f"Achievement earned  •  {self.achievement}",
                      400, 395, 20, GOLD, center=True)
        if self.endless and self.won:
            self.button("Next endless round", (260, 416, 280, 46), self.continue_endless)
        elif self.won and self.level < len(LEVELS):
            self.button("Next level", (260, 416, 280, 46),
                        lambda: self.start_level(self.level + 1))
        if not self.endless:
            self.button("Level rankings", (555, 475, 215, 46), self.open_global_scores, 20)
        self.button("New endless run" if self.endless else "Replay level", (260, 475, 280, 46), self.begin_endless if self.endless else lambda: self.start_level(self.level))
        self.button("Shop", (260, 534, 135, 46), lambda: self.show("shop"))
        self.button("World map", (405, 534, 135, 46), lambda: self.show("map"))

    def resize_round(self, starting=False):
        """Use the available phone height for the meadow and keep a round alive on rotation."""
        height = int(getattr(self.phone, "portraitHeight", 0) or 0) if self.phone and (starting or self.state == "play") and not self.dev_open else 0
        size = (460, height) if height else (WIDTH, HEIGHT)
        if self.screen.get_size() == size:
            return
        old = self.field
        self.portrait = bool(height)
        self.field = pygame.Rect(6, 99, 448, height - 167) if height else FIELD.copy()
        self.screen = pygame.Surface(size)
        self.scene = pygame.Surface(size)
        pygame.display.set_mode(size)
        if self.phone and hasattr(self.phone, "setPortrait"):
            self.phone.setPortrait(self.portrait)
        self.touch_target = None
        if starting or self.state != "play":
            return

        def remap(point):
            return (self.field.left + (point[0] - old.left) * self.field.width / old.width,
                    self.field.top + (point[1] - old.top) * self.field.height / old.height)

        # Keep the original vectors so berry age and curse tracking retain their keys.
        points = [self.position, self.competitor, self.fox_escape_target]
        points.extend(berry[0] for berry in self.berries)
        if self.magic_berry:
            points.append(self.magic_berry[0])
        if self.hazard:
            points.append(self.hazard[0])
        for point in points:
            point.update(remap(point))
        for rect in self.obstacles:
            rect.center = remap(rect.center)
            rect.clamp_ip(self.field)
        self.keep_bear_in_field()
        self.velocity.update(0, 0)
        self.pawprints.clear()
        self.particles.clear()
        self.messages.clear()
        self.make_scene(self.page)

    def draw_portrait_hud(self, title):
        """Keep the thumb play area clear and put round controls above it."""
        self.text(title, 14, 10, 30 if self.fonts[30].size(title)[0] < 342 else 24)
        self.button("Pause", (362, 5, 90, 52), self.pause_portrait, 24)
        goal = self.mode in ("adventure", "endless")
        score = f"{self.score:,} / {self.target:,}" if goal else f"{self.score:,}"
        self.text(f"{score} pts", 14, 49, 30, GOLD)
        if self.mode == "relaxation":
            clock = "No timer"
        elif self.mode == "survival":
            clock = f"{int(self.mode_elapsed)}s elapsed"
        else:
            clock = f"{math.ceil(self.remaining)}s left" if self.saved["timer_display"] != "Bar" else ""
        self.text(clock, 280, 62, 24, CREAM)
        if goal:
            self.draw_hud_bar(14, 76, 250, self.score / max(1, self.target), GOLD)
        if math.isfinite(self.remaining) and self.saved["timer_display"] in ("Both", "Bar"):
            self.draw_hud_bar(280, 83, 164, self.remaining / max(1, self.timer_bar_capacity),
                              UI_COLORS["Warning"] if self.remaining <= 10 else "#96d48a")
        row = self.field.bottom + 4
        stats = [f"+{self.round_coins} coins", f"Combo {self.combo}"]
        if self.mode not in ("relaxation", "speed"):
            stats.append(f"Hearts {self.hearts}")
        self.text("   ·   ".join(stats), 14, row, 24, GOLD)
        if self.finale:
            _, _, required, objective = self.finale
            self.text(f"{objective}: {min(required, self.finale_progress())}/{required}", 14, row+21, 20)
        effects = [f"{kind} {math.ceil(seconds)}s" for kind, seconds in self.magic_effects.items() if seconds > 0]
        note = "Cursed berries may chase you!" if self.cursed_notice > 0 else self.magic_notice if self.magic_notice_timer > 0 else ""
        self.text("  ·  ".join(effects) or note, 14, row + (41 if self.finale else 25), 20)

    def pause_portrait(self):
        self.focus_paused = True
        self.touch_target = None

    def draw(self):
        self.resize_round()
        self.phone_active = bool(self.phone and self.phone.active)
        self.phone_options.clear()
        self.phone_details.clear()
        self.screen.fill(UI_COLORS["Background"])
        self.buttons.clear()
        screens = {
            "menu": self.draw_menu, "map": self.draw_map, "shop": self.draw_shop,
            "achievements": self.draw_achievements, "play": self.draw_play,
            "result": self.draw_result, "regional_result": self.draw_regional_result, "players": self.draw_players,
            "new_player": self.draw_new_player, "delete_player": self.draw_delete_player,
            "leaderboard": self.draw_leaderboard, "audio": self.draw_audio,
            "modes": self.draw_modes, "adventure": self.draw_adventure,
            "statistics": self.draw_statistics, "settings": self.draw_settings, "help": self.draw_help,
            "display": self.draw_display,
        }
        screens[self.state]()
        if self.warning and self.state != "play":
            self.text(self.warning, 400, 612, 20, GOLD, center=True)
        if self.dev_backup is not None:
            self.text("DEV TEST - not saved", 8, 2, 20, "#a3e8a1")
            if self.dev_stats:
                self.text(f"FPS {self.clock.get_fps():.1f}", 650, 2, 20, GOLD)
            if self.dev_open:
                self.draw_dev()
        if self.focus_paused and self.state == "play" and not self.dev_open:
            self.buttons.clear()
            if self.portrait:
                y = self.field.centery - 96
                pygame.draw.rect(self.screen, UI_COLORS["Panel"], (62,y,336,198), border_radius=14)
                self.text("Paused",230,y+12,42,center=True)
                self.button("Resume",(86,y+61,288,57),self.resume_focus,30)
                leave = "World map" if self.mode in ("adventure", "endless") else "Finish round"
                self.button(leave,(86,y+128,288,52),lambda: self.finish(False, True))
            else:
                pygame.draw.rect(self.screen, UI_COLORS["Panel"], (220,250,360,120), border_radius=12)
                self.text("Paused",400,265,42,center=True)
                self.button("Resume",(300,320,200,36),self.resume_focus)
        window = pygame.display.get_surface()
        picture = self.picture_rect()
        window.fill(UI_COLORS["Background"])
        if picture.size == self.screen.get_size():
            window.blit(self.screen, picture)
        else:
            scale = pygame.transform.scale if self.saved["graphics_quality"] == "Low" else pygame.transform.smoothscale
            scaled_screen = scale(self.screen, picture.size)
            window.blit(scaled_screen, picture)
        pygame.display.flip()
        self.update_phone_menu()

    def update_phone_menu(self):
        if not self.phone_active:
            self.phone_snapshot = None
            self.touch_target = None
            return
        subtitle = ""
        if self.state == "players" and self.selecting_startup_player:
            subtitle = "Choose your player or start a new adventure."
        elif self.state in ("players", "menu", "adventure"):
            subtitle = f"{self.player_name} · {self.saved['coins']:,} Berry Coins"
        heading = ""
        if self.state == "map":
            heading = REGIONS[self.page][0]
            subtitle = f"Region {self.page + 1} of {len(REGIONS)} · Page {self.map_half + 1}/2"
        elif self.state == "shop":
            heading = "Regional Berry Shop" if self.saved["pending_shop"] else "Berry Shop"
            subtitle = f"{self.saved['coins']:,} coins · {self.shop_department}"
        elif self.state == "help":
            subtitle = self.help_tab
        elif self.state in ("result", "regional_result") and self.phone_details:
            heading = self.phone_details.pop(0)
            subtitle = self.phone_details.pop(0) if self.phone_details else ""
        options = tuple(self.phone_options) if not self.dev_open else ()
        snapshot = (self.state, subtitle, options, self.name_error, self.warning, self.dev_open, heading, tuple(self.phone_details))
        if snapshot != self.phone_snapshot:
            self.phone_snapshot = snapshot
            self.phone.render(json.dumps(snapshot))

    def handle_phone_input(self):
        if not self.phone_active:
            return
        for screen, kind, value in json.loads(str(self.phone.take())):
            if screen != self.state:
                continue
            if kind == "name" and screen == "new_player":
                self.new_name = value[:20]
                self.create_player()
            elif kind == "back" and screen == "new_player":
                self.show("players")
            elif kind == "steer" and screen == "play" and not self.focus_paused and not self.dev_open:
                if self.field.collidepoint(value):
                    self.touch_target = tuple(value)
            elif kind == "tap":
                for rect, action in self.buttons:
                    if rect.collidepoint(value):
                        action()
                        break

    # KEYBOARD AND MOUSE INPUT
    # Menu clicks and the hidden teleport are handled here. Held movement keys are read in update_play.
    def handle_event(self, event):
        if event.type == pygame.VIDEORESIZE and not self.phone_active and not self.selecting_startup_player and self.saved["display_mode"] == "Windowed":
            self.saved["window_size"] = list(event.size)
            self.save()
        if event.type == getattr(pygame, "WINDOWFOCUSLOST", -1) and self.state == "play":
            self.focus_paused = True
        if event.type == pygame.KEYDOWN:
            mods = event.mod
            if not self.selecting_startup_player and (event.key == pygame.K_F11 or (event.key == pygame.K_RETURN and mods & pygame.KMOD_ALT)):
                self.toggle_fullscreen()
                return
            if not self.selecting_startup_player and event.key == pygame.K_d and mods & pygame.KMOD_CTRL and mods & pygame.KMOD_SHIFT:
                self.toggle_dev()
                return
            if self.dev_backup is not None and self.dev_shortcut(event.key):
                return
            if self.dev_open:
                if event.key == pygame.K_ESCAPE:
                    self.dev_open = False
                return
            if self.focus_paused and self.state == "play":
                if event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                    self.resume_focus()
                return
        if event.type == pygame.QUIT:
            if self.state == "play":
                self.finish(False, True)
            self.running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_position = self.mouse_on_picture(event.pos)
            for rect, action in self.buttons:
                if rect.collidepoint(mouse_position):
                    action()
                    break
        elif event.type == pygame.TEXTINPUT and self.state == "new_player":
            self.new_name = (self.new_name + event.text)[:20]
            self.name_error = ""
        elif event.type == pygame.KEYDOWN:
            if self.state == "shop" and self.saved["pending_shop"] and event.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_KP_ENTER):
                if event.key != pygame.K_ESCAPE:
                    self.leave_region_shop()
                return
            if self.state == "regional_result" and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.leave_regional_result("next" if self.saved["regional_result"]["level"] < len(LEVELS) else "menu")
                return
            if self.state == "players" and self.selecting_startup_player and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.switch_player(self.player_name)
            elif self.state == "menu" and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.show("modes")
            elif self.state == "modes" and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.resume_adventure()
            elif event.key == pygame.K_ESCAPE:
                if self.state == "play":
                    self.finish(False, True)
                elif self.state == "regional_result":
                    self.leave_regional_result("map")
                elif self.state == "result":
                    self.show("modes" if self.mode in ("relaxation", "speed", "survival") else "map")
                elif self.state == "shop":
                    self.show(self.shop_return if self.shop_return in ("map", "result", "menu") else "menu")
                elif self.state in ("audio", "display"):
                    self.show("settings")
                elif self.state == "help":
                    self.show("menu")
                elif self.state == "players" and self.selecting_startup_player:
                    self.exit_game()
                elif self.state in ("players", "leaderboard", "achievements", "statistics"):
                    self.show("adventure")
                elif self.state in ("new_player", "delete_player"):
                    self.show("players")
                elif self.state == "menu":
                    self.running = False
                else:
                    self.show("menu")
            elif event.key == pygame.K_x and self.state == "play" and self.dev_backup is not None and self.owner_can_test():
                # The secret X key jumps to a random berry when one is available.
                fresh_positions = [position for position, kind in self.berries if kind != SPOILED_BERRY]
                destination = random.choice(fresh_positions) if fresh_positions else self.field.center
                self.position = pygame.Vector2(destination)
                self.keep_bear_in_field()
            elif self.state == "new_player":
                if event.key == pygame.K_BACKSPACE:
                    self.new_name = self.new_name[:-1]
                    self.name_error = ""
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    self.create_player()

    async def run(self):
        self.audio.update(self.state, self.level, self.saved)
        self.draw()
        self.clock.tick()
        while self.running:
            await asyncio.sleep(1 / self.saved["fps_limit"])
            elapsed = self.clock.tick() / 1000
            self.animation_time += elapsed
            was_playing = self.state == "play" and not self.dev_open and not self.focus_paused
            if self.dev_backup is not None and not self.owner_can_test():
                self.exit_dev()
            self.handle_phone_input()
            for event in pygame.event.get():
                if self.phone_active and self.state == "new_player" and event.type in (pygame.KEYDOWN, pygame.TEXTINPUT):
                    continue
                self.handle_event(event)
                if not self.running:
                    break
            if self.running:
                if was_playing and self.state == "play" and not self.dev_open and not self.focus_paused:
                    # Substeps keep collision checks consistent at different frame rates.
                    left = min(elapsed, .25) * self.dev_speed
                    while left > 0 and self.state == "play":
                        step = min(left, 1/60)
                        self.update_play(step, step)
                        left -= step
                track_before = self.audio.active_track
                ambient_before = self.audio.active_region
                self.audio.update(self.state, self.level, self.saved,
                                  self.remaining if self.state == "play" else None)
                if (track_before != self.audio.active_track or
                        ambient_before != self.audio.active_region):
                    self.clock.tick()  # Do not charge the timer for generating a new track.
                self.draw()
                document.documentElement.dataset.gameState = self.state


# STARTUP
# Pygame starts here when you run this file directly.
async def main():
    await window.bearAccount.ready
    # Allow the device to choose its sample rate and speaker count.
    audio_changes = pygame.AUDIO_ALLOW_FREQUENCY_CHANGE | pygame.AUDIO_ALLOW_CHANNELS_CHANGE
    pygame.mixer.pre_init(44100, -16, 2, 512, allowedchanges=audio_changes)
    pygame.init()
    try:
        game = Game()
        document.getElementById("loading").hidden = True
        document.getElementById("canvas").focus()
        await game.run()
    finally:
        pygame.quit()


try:
    await main()
except Exception:
    window.showGameError()
    raise
else:
    window.showGameEnded()
