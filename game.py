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
# PICKLE EASTER EGGS
# SECRET BEAR TRAILS
# BERRY VALUES AND RARITY
# BERRY BUNDLES
# BERRY SPAWN SETTINGS
# BERRY MAGIC SETTINGS
# BEAR CHARACTER COLLECTION
# SHOP PRICES AND UNLOCKS
# BEAR SKILL TREES
# SAVE DATA
# PLAYER PROFILES AND LEADERBOARD
# MUSIC AND SOUND
# BEAR, FOX AND BERRY SHAPES
# LEVEL SETUP AND SPAWNING
# HAZARD FORECAST AND ALERTS
# RESULTS AND REWARDS
# SHOP AND AUDIO ACTIONS
# MOVEMENT, TIMER, AND PICKUPS
# SCENERY AND WEATHER
# MENUS, MAP, AND SCOREBOARD
# WORLD ATLAS NAVIGATION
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
# hehe: the berry thieves are multiplying.
FOX_VARIANTS = {"Sneaky Fox": (1.0, 1.0), "Swift Fox": (.88, 1.25),
                "Shadow Fox": (1.0, 1.18), "Tiny Bandit Fox": (.28, 1.6)}
FOX_BANDIT_CHANCES = (.005, .01, .02, .03)
FOX_LIMITS = ((1,1,2,2),(1,2,2,3),(1,2,3,4),(2,3,4,5),(2,3,5,6),(3,4,5,7))
BANDIT_ACHIEVEMENT = "Caught Red-Pawed!"
FOX_SPEED = 100
FOX_ESCAPE_SPEED = 155
FOX_ESCAPE_TIME = 0.9
FOX_COLLISION_RADIUS = 22
FOX_BEAR_RADIUS = 25
FOX_KNOCKBACK_FORCE = 240
FOX_KNOCKBACK_DURATION = .25
FOX_COLLISION_COOLDOWN = .8
FOX_TRAIL_LIFETIME = 3.0
FOX_TRAIL_INTERVAL = .12
FOX_TRAIL_MAX = 30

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

REGIONS += [('Ancient Golden Sands', '#dcb879', '#a57942', 'Desert Explorer'), ('Tropical Paradise', '#83c8ad', '#367b64', 'Island Explorer'), ('Cherry Blossom Grove', '#e0b1c0', '#a95c87', 'Blossom Explorer'), ('Mushroom Kingdom', '#a88bb2', '#744a83', 'Mushroom Explorer'), ('Lost Temple', '#91a284', '#666c53', 'Temple Explorer'), ('Kingdom of Clouds', '#c3dcea', '#7eabc6', 'Cloud Explorer'), ('Haunted Hollow', '#756783', '#483952', 'Hollow Explorer'), ('Candy Wonderland', '#eab1cb', '#ba689f', 'Candy Explorer'), ('Cosmic Frontier', '#555c91', '#34345b', 'Cosmic Explorer'), ('Eternal Berry Kingdom', '#d2b775', '#866b43', 'Eternal Champion')]
TOTAL_LEVELS = 1000
# Four new expeditions through distinct named regions, each with ten levels.
# Biome IDs preserve familiar weather, hazards and movement rules.
EXPEDITIONS = [
    ("Dewdrop Meadows", "Copperleaf Grove", "Frostglass Peaks", "Glowcap Forest",
     "Silverstar Basin", "Emerald Canopy", "Rainshadow Valley", "Ashen Ridge",
     "Sapphire Caverns", "Crownwood Vale", "Sunstone Dunes", "Coral Coast",
     "Petalbrook", "Toadstool Thicket", "Mossstone Ruins", "Skyberry Isles",
     "Whispering Hollow", "Sugarplum Hills", "Comet Meadows", "Amber Palace"),
    ("Fernlight Fields", "Maplewhisper Hills", "Snowbell Pass", "Runeberry Woods",
     "Moonbeam Lake", "Orchid Jungle", "Thundercloud Pass", "Lavaflower Gorge",
     "Quartz Gardens", "King's Orchard", "Mirage Oasis", "Seaglass Shore",
     "Peach Blossom Vale", "Lanterncap Grotto", "Vinebound Citadel", "Mistpeak Gardens",
     "Ghostlight Woods", "Caramel Creek", "Nebula Springs", "Sunlit Court"),
    ("Clovercrest", "Russet Ravine", "Glacierheart Lake", "Wispwood",
     "Astral Brook", "Wildvine Basin", "Monsoon Marsh", "Cinderfall Crater",
     "Opal Tunnels", "Heritage Forest", "Golden Mirage", "Coconut Cove",
     "Rosepetal Ridge", "Mycelium Meadows", "Forgotten Observatory", "Nimbus Valley",
     "Midnight Hollow", "Marshmallow Meadow", "Meteor Gardens", "Starlit Citadel"),
    ("Evergreen Haven", "Harvest Crown", "Diamond Snowfields", "Faelight Sanctuary",
     "Aurora Gardens", "Rainforest Crown", "Tempest Sanctuary", "Phoenix Mountain",
     "Prismatic Caverns", "The Last Woodland", "Dillweed Dunes", "Paradise Lagoon",
     "Blossom Crown", "Grand Sporewood", "Ancient Labyrinth", "Heavenly Orchard",
     "Moonshade Keep", "Sugarstar Kingdom", "Beyond the Cosmos", "Everlasting Sanctuary"),
]
REGION_BIOMES = list(range(len(REGIONS)))
for expedition in EXPEDITIONS:
    for biome, name in enumerate(expedition):
        _, ground, trees, _ = REGIONS[biome]
        REGIONS.append((name, ground, trees, name + " Champion"))
        REGION_BIOMES.append(biome)
REGION_ENDS = list(range(10, TOTAL_LEVELS + 1, 10))

# WORLD ATLAS NAVIGATION
# New regions automatically appear in the atlas; no hand-written map pages.
ATLAS_REGIONS_PER_CHAPTER = 10
ATLAS_CARDS_PER_PAGE = 10
ATLAS_CHAPTER_NAMES = (
    "Woodland Beginnings", "Ancient Kingdoms", "Dewdrop Expedition",
    "Sunstone Expedition", "Fernlight Expedition", "Mirage Expedition",
    "Clovercrest Expedition", "Golden Mirage Expedition",
    "Evergreen Expedition", "Everlasting Adventure",
)

def atlas_chapter_name(index):
    return ATLAS_CHAPTER_NAMES[index] if index < len(ATLAS_CHAPTER_NAMES) else f"New Horizons {index + 1}"

def atlas_chapter_count():
    return math.ceil(len(REGIONS) / ATLAS_REGIONS_PER_CHAPTER)

def atlas_region_bounds(index):
    return (REGION_ENDS[index-1] + 1 if index else 1, REGION_ENDS[index])

def atlas_chapter_bounds(index):
    first_region = index * ATLAS_REGIONS_PER_CHAPTER
    last_region = min(len(REGIONS), first_region + ATLAS_REGIONS_PER_CHAPTER) - 1
    return atlas_region_bounds(first_region)[0], atlas_region_bounds(last_region)[1]

# Expansion targets grow gradually; longer rounds allow finale objectives.
for region_index, region in enumerate(REGIONS[10:20], 10):
    for stage in range(1, 11):
        level = region_index * 10 + stage
        name = region[0] + " " + str(stage)
        LEVELS.append((name, 7050 + (level - 100) * 20, 85 if stage == 10 else 75))

# After level 200, keep score growth bounded and extend round times.
# Goals rotate between easier and tougher stages instead of growing forever.
STAGE_NAMES = ("Arrival", "Hidden Trail", "Berry Brook", "Winding Path",
               "Quiet Grove", "Wild Crossing", "Secret Clearing", "High Ridge",
               "Deep Wilds", "Sanctuary")
for region_index in range(20, len(REGIONS)):
    for stage in range(1, 11):
        level = region_index * 10 + stage
        target = 9050 + min(1950, (level - 200) * 3) + (stage - 1) * 50
        seconds = 95 + min(35, (region_index - 20) // 2)
        LEVELS.append((REGIONS[region_index][0] + " - " + STAGE_NAMES[stage-1],
                       round(target / 25) * 25, seconds + (12 if stage == 10 else 0)))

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

FINALES.update({110: ('Pharaoh’s Harvest', 'rich', 15, 'Rare berries'), 120: ('Tropical Treasure', 'fresh', 35, 'Fresh berries'), 130: ('Blossom Festival', 'combo', 10, 'Best combo'), 140: ('Mushroom Madness', 'types', 5, 'Different fresh berry types'), 150: ('Temple Guardian', 'fresh', 40, 'Fresh berries'), 160: ('Above the Clouds', 'combo', 12, 'Best combo'), 170: ('Curse of the Hollow', 'time', 35, 'Seconds survived'), 180: ('Sweet Celebration', 'magic', 4, 'Magic berries'), 190: ('Cosmic Collector', 'rich', 20, 'Rare berries'), 200: ('The Ultimate Harvest', 'magic', 5, 'Magic berries')})
# Every new region has a named finale and an extra objective.
FINAL_OBJECTIVES = [
    ("fresh", 45, "Fresh berries"), ("rich", 18, "Rare berries"),
    ("combo", 12, "Best combo"), ("magic", 4, "Magic berries"),
    ("types", 5, "Different fresh berry types"), ("time", 40, "Seconds survived"),
]
for index in range(20, len(REGIONS)):
    end = (index + 1) * 10
    kind, amount, label = FINAL_OBJECTIVES[(index - 20) % len(FINAL_OBJECTIVES)]
    FINALES[end] = (REGIONS[index][0] + " Trial", kind, amount, label)
FINALES[910] = ("The Great Pickle Panic", "fresh", 45, "Fresh pickles")
FINALES[1000] = ("The Thousandth Harvest", "magic", 5, "Magic berries")
for finale_level, finale in FINALES.items():
    if finale_level > 100:
        _, target, seconds = LEVELS[finale_level-1]
        LEVELS[finale_level-1] = (finale[0], target, seconds)

def region_for(level):
    for index, end in enumerate(REGION_ENDS):
        if level <= end:
            return index
    return len(REGIONS) - 1

def biome_for(level):
    return REGION_BIOMES[region_for(level)]


# PICKLE EASTER EGGS
# hehe: 9, 91, 910. Why pickles? Why not?
PICKLE_LEVELS = {9: "spoiled", 91: "rain", 910: "everything"}


# SECRET BEAR TRAILS
# hehe: the woods have more secrets than the world map admits.
# Keys are entrance levels, NOT additional campaign levels.
# (Required bear, secret title, points, seconds, extra goal, goal amount,
#  goal label, first-clear coins, ground color, tree color)
SECRET_TRAILS = {
    25: ("Polar Bear", "The Frozen Hideaway", 1600, 75, "fresh", 22,
         "Fresh berries", 350, "#bbdce6", "#436e87"),
    36: ("Panda", "Bamboo Heart Garden", 1800, 80, "types", 4,
         "Different fresh berry types", 500, "#a4c891", "#467254"),
    56: ("Spirit Bear", "Whisper of the Wisps", 2400, 85, "magic", 3,
         "Magic berries", 700, "#a7a2cd", "#605486"),
    79: ("Golden Bear", "The Gilded Orchard", 3000, 85, "rich", 12,
         "Rare berries", 950, "#d5ad61", "#987a36"),
    91: ("Moon Bear", "Moonlight's Secret", 3400, 90, "time", 35,
         "Seconds survived", 1200, "#68719e", "#37395e"),
    171: ("Shadow Bear", "The Bandit's Burrow", 3800, 95, "combo", 10,
          "Best combo", 1500, "#777b6d", "#414c41"),
    420: ("Galaxy Bear", "Beyond the Berry Stars", 5200, 100, "magic", 4,
          "Magic berries", 2500, "#625c9a", "#36305f"),
    950: ("Royal Bear", "The Forgotten Royal Vault", 6200, 110, "rich", 18,
          "Rare berries", 4000, "#c7a15e", "#76573b"),
}

DIFFICULTIES = [
    ("Cozy", 1.5, .75, 5), ("Normal", 1, 1, 3),
    ("Hard", .8, 1.25, 2), ("Nightmare", .65, 1.5, 1),
]

DAMAGE_INVINCIBILITY = 2.0  # Seconds of protection after a hit.

# hehe: even a bear deserves a little help.
MERCY_ATTEMPTS = 5
MERCY_MESSAGE = "Wap wap not able to pass this level let me give you a hand"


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

# BERRY BUNDLES
# Each fresh pickup is a (position, kind, count) tuple. The BERRIES table
# still stores the value of ONE berry. Hehe: twice the berries, twice the points.
BUNDLE_COUNTS = (1, 2, 3)
BUNDLE_WEIGHTS = (70, 23, 7)

def berry_bundle_count(kind):
    # Spoiled and magical berries remain single hazards and power-ups.
    return 1 if kind == SPOILED_BERRY else random.choices(BUNDLE_COUNTS, BUNDLE_WEIGHTS)[0]

def berry_value(kind, count=1):
    return BERRIES[kind][2] * (1 if kind == SPOILED_BERRY else count)

def berry_radius(count):
    # Approximate cluster radius for spawn separation and contact.
    return (12, 19, 21)[count-1]

FIRST_SPOILED_LEVEL = 6
SPOILED_SPAWN_WEIGHT = 8
# Indexed by Cozy, Normal, Hard and Nightmare.
SPOILED_BERRY_LIMITS = (3, 5, 8, 12)
SPOILED_BERRY_COOLDOWNS = (15.0, 12.0, 10.0, 8.0)
ICE_BERRY_SPEEDS = (20, 35, 50, 70)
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
SPAWN_SETTINGS += [(38, 1.12, 48)] * 10
SPAWN_SETTINGS += [(40, 1.02, 50)] * (len(REGIONS) - len(SPAWN_SETTINGS))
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
    "Magnet": ("#b69af0", 31, 8, "Attracts fresh berries for 8 seconds."),
    "Shield": ("#74b7c5", 51, 6, "Blocks health damage for 6 seconds."),
    "Speed": ("#edd269", 71, 8, "35% faster for 8 seconds."),
    "Golden": ("#e7bd50", 91, 10, "Double collection coins for 10 seconds."),
    "Purifying": ("#91cf9e", 111, 0, "Turns nearby spoiled berries into fresh ones."),
    "Repellent": ("#db986b", 131, 8, "Foxes flee for 8 seconds."),
    "Combo": ("#eb8e61", 151, 10, "Keeps combo alive for 10 seconds."),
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

CHARACTER_COLORS.update({'Cinnamon Bear': ('#b65d38', '#743b24', '#eac19a'), 'Sun Bear': ('#292725', '#191817', '#b49a71'), 'Moon Bear': ('#343a47', '#20232c', '#e2e3df'), 'Sloth Bear': ('#504039', '#302722', '#c3a78c'), 'Blue Glacier Bear': ('#7aafca', '#4a7998', '#dceef7'), 'Cherry Blossom Bear': ('#e2a2bb', '#b97696', '#ffe5ed'), 'Shadow Bear': ('#443453', '#251d30', '#a791b8'), 'Crystal Bear': ('#79c9ca', '#468eaa', '#d5ffff'), 'Galaxy Bear': ('#464077', '#282440', '#c8bbef'), 'Royal Bear': ('#c6a36a', '#8e693e', '#fff0c4')})
CHARACTERS = [(n,p,51 if n=="Spirit Bear" else 71 if n=="Golden Bear" else l,c,a) for n,p,l,c,a in CHARACTERS]
CHARACTERS += [('Cinnamon Bear', 350, 15, ('#b65d38', '#743b24', '#eac19a'), '15% longer combo window'), ('Sun Bear', 850, 45, ('#292725', '#191817', '#b49a71'), '10% more golden berry points'), ('Moon Bear', 1800, 85, ('#343a47', '#20232c', '#e2e3df'), 'More visibility in darkness'), ('Sloth Bear', 2200, 95, ('#504039', '#302722', '#c3a78c'), '25% less fox knockback'), ('Blue Glacier Bear', 2600, 115, ('#7aafca', '#4a7998', '#dceef7'), 'Frozen lasts 3s longer'), ('Cherry Blossom Bear', 3000, 125, ('#e2a2bb', '#b97696', '#ffe5ed'), 'Heart berries heal twice'), ('Shadow Bear', 3800, 165, ('#443453', '#251d30', '#a791b8'), 'Shorter curse detection'), ('Crystal Bear', 4500, 175, ('#79c9ca', '#468eaa', '#d5ffff'), '20% longer magic effects'), ('Galaxy Bear', 5500, 185, ('#464077', '#282440', '#c8bbef'), '15% more fresh berry points'), ('Royal Bear', 7500, 200, ('#c6a36a', '#8e693e', '#fff0c4'), '5 extra seconds')]
CHARACTERS.sort(key=lambda row: row[2])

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
# Each rank is a separate permanent purchase, preserving the original save format.
# Name, first unlock, ranks, starting price, effect per rank.
RANKED_UPGRADES = [
    ("Strong Paws", 5, 5, 180, "+5% speed"),
    ("Bigger Basket", 10, 5, 220, "+5% fresh points"),
    ("Quick Reflexes", 20, 4, 350, "+0.25s protection"),
    ("Golden Touch", 30, 5, 450, "+5% coin bonus"),
    ("Magnet Reach", 40, 5, 550, "+10px magnet range"),
    ("Thick Fur", 50, 5, 650, "8% less fox knockback"),
    ("Magic Mastery", 60, 5, 750, "+5% magic duration"),
    ("Ice Grip", 70, 5, 850, "10% less ice sliding"),
    ("Combo Master", 85, 5, 950, "+0.25s combo window"),
    ("Extra Heart", 100, 3, 1400, "+1 maximum heart"),
    ("Night Vision", 120, 5, 1200, "+10px visibility"),
    ("Curse Resistance", 140, 5, 1400, "5% less curse detection"),
    ("Lucky Bear", 160, 5, 1600, "+5% rare berry weight"),
    ("Master of Time", 180, 5, 1800, "+1s timed rounds"),
]
# hehe: a little less chaos in the upgrade shop.
LEGACY_UPGRADES = UPGRADES[:]
LEGACY_RANKS = RANKED_UPGRADES[:]
RANKED_UPGRADES = [
    ("Swift Paws", 4, 10, 180, 3, "% speed"),
    ("Berry Basket", 1, 10, 220, 3, "% points"),
    ("Healthy Bear", 9, 5, 750, 1, " hearts"),
    ("Protective Fur", 20, 5, 350, .3, "s protection"),
    ("Golden Touch", 30, 10, 450, 3, "% coins"),
    ("Magnet Master", 6, 10, 550, 10, "px magnet"),
    ("Steady Paws", 9, 5, 850, 10, "% ice control"),
    ("Heavy Paws", 50, 5, 650, 10, "% less knockback"),
    ("Time Keeper", 8, 10, 300, 1, "s extra time"),
    ("Magic Master", 60, 10, 750, 5, "% magic duration"),
    ("Combo Master", 85, 5, 950, .5, "s combo window"),
    ("Night Vision", 17, 5, 1200, 15, "px visibility"),
    ("Curse Protection", 140, 5, 1400, 7, "% less detection"),
    ("Lucky Harvest", 160, 5, 1600, 5, "% rare weight"),
]
# Keep distinct one-use shields and weather protection available.
UPGRADES = [row for row in LEGACY_UPGRADES if row[0] in ("Poison Shield", "Weather Cloak", "Guardian Charm")]
RANK_PREREQUISITES = {}
MAGIC_UPGRADES = []
MAGIC_RANK_VALUES = {
    "Rainbow": (10,20,"s"), "Clock": (5,10,"s"), "Heart": (1,3," hearts"),
    "Frozen": (5,10,"s"), "Magnet": (8,16,"s"), "Mystery": (1,2," effects"),
    "Shield": (6,12,"s"), "Speed": (8,16,"s"), "Golden": (10,20,"s"),
    "Purifying": (75,175,"px"), "Repellent": (8,16,"s"), "Combo": (10,20,"s"),
}
for name, unlock, ranks, price, step, unit in RANKED_UPGRADES:
    for rank in range(1, ranks+1):
        item = f"{name} {rank}"
        UPGRADES.append((item, round(price*1.25**(rank-1)), round(unlock+(200-unlock)*(rank-1)/max(1,ranks-1)), f"+{step*rank:g}{unit}"))
        if rank > 1: RANK_PREREQUISITES[item] = f"{name} {rank-1}"
for name, (_, unlock, _, _) in MAGIC_BERRIES.items():
    for rank in range(1,5):
        item = f"Magic {name} {rank}"
        MAGIC_UPGRADES.append((item, round(450*1.5**(rank-1)), round(unlock+(200-unlock)*(rank-1)/3), "Improve magical berry"))
        if rank > 1: RANK_PREREQUISITES[item] = f"Magic {name} {rank-1}"


ACCESSORIES = [
    ("Red Scarf", 75, 1, "A warm scarf for the trail"),
    ("Explorer Hat", 150, 5, "A wide-brimmed woodland hat"),
    ("Golden Crown", 500, 12, "A crown for a berry champion"),
]

ACCESSORIES += [('Flower Crown', 150, 5, 'Cosmetic accessory'), ('Bow Tie', 200, 10, 'Cosmetic accessory'), ('Berry Backpack', 400, 15, '+5% coins'), ('Lucky Clover', 450, 20, 'More rare berries'), ('Snow Goggles', 550, 25, '25% less ice sliding'), ('Top Hat', 600, 30, 'Cosmetic accessory'), ('Butterfly Wings', 650, 35, 'Cosmetic accessory'), ('Expedition Hat', 700, 40, 'Cosmetic accessory'), ('Pocket Watch', 900, 50, '+3 seconds'), ('Moon Pendant', 1000, 55, 'Cosmetic accessory'), ('Fox Tail', 1100, 60, 'Cosmetic accessory'), ('Rain Hat', 1200, 65, 'Cosmetic accessory'), ('Woodland Lantern', 1300, 70, 'More visibility'), ('Flame Crown', 1400, 80, 'Cosmetic accessory'), ('Shield Pendant', 1500, 85, '+0.5s protection'), ('Crystal Tiara', 1600, 90, 'Cosmetic accessory'), ('Magical Cape', 1800, 100, '+15% magnet range'), ('Pyramid Hat', 2000, 110, '+15% desert coins'), ('Sunglasses', 2100, 115, 'Cosmetic accessory'), ('Tropical Flower', 2200, 120, 'Cosmetic accessory'), ('Sakura Crown', 2400, 130, 'Cosmetic accessory'), ('Mushroom Hat', 2600, 140, 'Cosmetic accessory'), ('Ancient Amulet', 2800, 150, 'Cosmetic accessory'), ('Cloud Wings', 3000, 160, 'Cosmetic accessory'), ('Witch Hat', 3200, 170, 'Cosmetic accessory'), ('Candy Crown', 3500, 180, 'Cosmetic accessory'), ('Astronaut Helmet', 3800, 185, 'Cosmetic accessory'), ('Celestial Cape', 4000, 190, 'Cosmetic accessory'), ('Angel Wings', 4500, 195, '+5% movement speed'), ('Legendary Crown', 6000, 200, '+10% coins')]

# Regional scarves unlock at each region finale.
REGION_SCARVES = ["Oak Scarf", "Autumn Scarf", "Frost Scarf", "Fairy Scarf", "Star Scarf",
                  "Jungle Scarf", "Storm Scarf", "Ember Scarf", "Crystal Scarf", "Royal Scarf"]
SCARF_COLORS = ["#557d36", "#e27d36", "#85d5f3", "#c78ee8", "#5268bf",
                "#18987a", "#788aab", "#ed5340", "#59c8cd", "#e7bb51"]
REGION_SCARVES += ['Sand Scarf', 'Island Scarf', 'Blossom Scarf', 'Mushroom Scarf', 'Temple Scarf', 'Cloud Scarf', 'Haunted Scarf', 'Candy Scarf', 'Cosmic Scarf', 'Eternal Scarf']
SCARF_COLORS += ['#dcb879', '#83c8ad', '#e0b1c0', '#a88bb2', '#91a284', '#c3dcea', '#756783', '#eab1cb', '#555c91', '#d2b775']
REGION_SCARVES += [region[0] + " Scarf" for region in REGIONS[20:]]
SCARF_COLORS += [region[1] for region in REGIONS[20:]]
ACCESSORIES += [(name, 100 + 50 * i, (i + 1) * 10, "Regional collectible scarf")
                for i, name in enumerate(REGION_SCARVES)]


# BEAR SKILL TREES
# hehe: knowledge is berry powerful.
SKILL_TREES = {
    "Forager": [("Berry Sense", "Highlight rare berries within 180px."),
        ("Bush Whisperer", "Coming soon: extra berries from bushes."),
        ("Honey Expert", "Coming soon: reduce bee aggression."),
        ("Secret Finder", "Coming soon: more secret portals."),
        ("Nature's Blessing", "10% chance to double fresh berry points.")],
    "Guardian": [("Second Chance", "Survive one fatal hit per level."),
        ("Gentle Landing", "25% less fox knockback."),
        ("Bee Keeper", "Coming soon: repel bee swarms."),
        ("Curse Breaker", "25% chance to purify cursed pickups."),
        ("Unbreakable", "Once per level: 5s shield at one heart.")],
    "Mystic": [("Magic Sense", "Show a beacon above magical berries."),
        ("Magic Echo", "15% chance to repeat a magic effect."),
        ("Time Bubble", "Magic pickups slow enemies for 4s."),
        ("Magic Fusion", "10% more points with two active powers."),
        ("Enchanted Harvest", "3% chance to spawn magic on fresh pickup.")],
    "Trickster": [("Sneaky Paws", "Foxes ignore nearby berries within 80px of you."),
        ("Berry Decoy", "Magic pickups repel foxes for 3s."),
        ("Pickpocket", "Recover stolen berries from nearby fleeing foxes."),
        ("Lucky Escape", "20% chance to avoid fox knockback."),
        ("Master Bandit", "Extra 100 coins once per bandit encounter.")],
}
PENDING_SKILLS = {"Bush Whisperer", "Honey Expert", "Secret Finder", "Bee Keeper"}
SKILL_COLORS = ("#96d48a", "#91c7ed", "#d5a5ef", "#ffcf68")

def skill_budget(saved):
    return len(set(saved["completed_levels"]) & set(REGION_ENDS))

def skill_prerequisite(branch, index):
    # Skip future features so active abilities remain accessible.
    return next((name for name, _ in reversed(SKILL_TREES[branch][:index])
                 if name not in PENDING_SKILLS), None)

# SAVE DATA
# The save file sits beside this script. These are the starting values for a new game.
def new_save():
    return {
        "coins": 0, "high_score": 0, "unlocked_level": 1,
        "completed_levels": [], "secret_discovered": [], "secret_completed": [],
        "secret_best_scores": {}, "secret_best_times": {}, "skills": [], "best_scores": {}, "upgrades": [], "upgrade_v2": True, "legacy_upgrades": [],
        "accessories": [], "equipped_accessory": None, "achievements": [],
        "music": True, "sound": True, "difficulty": 1, "endless_best": 0,
        "mercy_level": 0, "mercy_failures": 0,
        "controls": "Hybrid",
        "timer_display": "Both", "hazard_alerts": True,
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

    discovered = data.get("secret_discovered", [])
    cleared = data.get("secret_completed", [])
    if isinstance(discovered, list):
        saved["secret_discovered"] = [n for n in SECRET_TRAILS if n in discovered]
    if isinstance(cleared, list):
        saved["secret_completed"] = [n for n in SECRET_TRAILS if n in cleared]
    saved["secret_discovered"] = sorted(set(saved["secret_discovered"]) | set(saved["secret_completed"]))
    for field in ("secret_best_scores", "secret_best_times"):
        records = data.get(field, {})
        if isinstance(records, dict):
            for n in saved["secret_discovered"]:
                value = records.get(str(n))
                if field == "secret_best_scores" and type(value) is int and value >= 0:
                    saved[field][str(n)] = value
                elif field == "secret_best_times" and n in saved["secret_completed"] and type(value) in (int, float) and 0 <= value < float("inf"):
                    saved[field][str(n)] = value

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
    if not data.get("upgrade_v2"):
        old = set(data.get("upgrades", [])) if isinstance(data.get("upgrades"), list) else set()
        legacy_prices = {row[0]: row[1] for row in LEGACY_UPGRADES}
        for name, unlock, ranks, price, desc in LEGACY_RANKS:
            legacy_prices.update({f"{name} {r}": price*r for r in range(1,ranks+1)})
        distinct = {row[0] for row in UPGRADES if row[0] in ("Poison Shield", "Weather Cloak", "Guardian Charm")}
        # Refund original purchase prices in full; players choose their new builds.
        saved["coins"] += sum(legacy_prices.get(name,0) for name in old-distinct)
        saved["legacy_upgrades"] = sorted(old-distinct)
        data = dict(data, upgrades=sorted(old & distinct))
    elif isinstance(data.get("legacy_upgrades"), list):
        saved["legacy_upgrades"] = data["legacy_upgrades"][:]
    for key, catalog in (("upgrades", UPGRADES + MAGIC_UPGRADES), ("accessories", ACCESSORIES)):
        owned = data.get(key)
        if isinstance(owned, list):
            saved[key] = [item[0] for item in catalog if item[0] in owned]
    for i, scarf in enumerate(REGION_SCARVES):
        if (i+1)*10 in saved["completed_levels"] and scarf not in saved["accessories"]:
            saved["accessories"].append(scarf)
    equipped = data.get("equipped_accessory")
    if equipped in saved["accessories"]:
        saved["equipped_accessory"] = equipped
    saved["achievements"] = [
        region[3] for index, region in enumerate(REGIONS, 1)
        if REGION_ENDS[index - 1] in saved["completed_levels"] or
        (isinstance(data.get("achievements"), list) and region[3] in data["achievements"])
    ]
    if isinstance(data.get("achievements"), list) and BANDIT_ACHIEVEMENT in data["achievements"]:
        saved["achievements"].append(BANDIT_ACHIEVEMENT)
    for key in ("music", "sound"):
        if type(data.get(key)) is bool:
            saved[key] = data[key]
    for key in ("music_volume", "effects_volume", "ambient_volume"):
        if type(data.get(key)) is int:
            saved[key] = max(0, min(100, data[key]))
    if type(data.get("difficulty")) is int and 0 <= data["difficulty"] < len(DIFFICULTIES):
        saved["difficulty"] = data["difficulty"]
    mercy_level = data.get("mercy_level")
    mercy_failures = data.get("mercy_failures")
    if type(mercy_level) is int and 1 <= mercy_level <= len(LEVELS):
        saved["mercy_level"] = mercy_level
        if type(mercy_failures) is int and 0 <= mercy_failures < MERCY_ATTEMPTS:
            saved["mercy_failures"] = mercy_failures
    if data.get("controls") in CONTROL_MODES:
        saved["controls"] = data["controls"]
    if type(data.get("hazard_alerts")) is bool:
        saved["hazard_alerts"] = data["hazard_alerts"]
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
    raw_skills = data.get("skills", [])
    if isinstance(raw_skills, list):
        for branch, rows in SKILL_TREES.items():
            for index, (name, _) in enumerate(rows):
                previous = skill_prerequisite(branch, index)
                if (name in raw_skills and name not in PENDING_SKILLS
                        and (previous is None or previous in saved["skills"])
                        and len(saved["skills"]) < skill_budget(saved)):
                    saved["skills"].append(name)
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
REGION_MUSIC += [(r[0]+" Theme", [base,base+4,base+7,base+9,base+7,base+4,base+2,0,base-3,base,base+5,base+7,base+5,base+2,base,0], .28 + i*.023, ("flute","pluck","bell","pad","drum","bass","brass")[i%7]) for i,r in enumerate(REGIONS[10:20]) for base in [53+i*2]]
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
            "mercy": [(440,.16),(311,.3)],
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
        sound = self.effects[effect] if isinstance(effect, int) else self.cues.get(effect, self.cues.get("magic_Mystery"))
        if sound is None: return
        sound.set_volume(saved["effects_volume"] / 100)
        sound.play()

    def update(self, state, level, saved, remaining=None):
        """Select audio by screen, crossfade only when a track changes."""
        if self.channel is None:
            return
        region = biome_for(level) if state in ("play", "result") else None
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
def draw_heart(screen, x, y, filled=True, size=22, pulse=False):
    """Draw a single outlined heart; empty hearts show missing health."""
    # A continuous silhouette avoids seams between circles and the point.
    outline = [(0.50, 0.95), (0.10, 0.53), (0.03, 0.34),
               (0.05, 0.20), (0.16, 0.08), (0.32, 0.06),
               (0.44, 0.14), (0.50, 0.24), (0.56, 0.14),
               (0.68, 0.06), (0.84, 0.08), (0.95, 0.20),
               (0.97, 0.34), (0.90, 0.53)]
    points = [(x + round(px * size), y + round(py * size))
              for px, py in outline]
    fill = ("#ff9aab" if pulse else "#e65c77") if filled else "#48484f"
    pygame.draw.polygon(screen, fill, points)
    pygame.draw.polygon(screen, "#612c40" if filled else "#a3a0a0", points, 2)
    if filled:
        pygame.draw.circle(screen, "#ffd4dc",
                           (x + round(size * .25), y + round(size * .25)),
                           max(1, size // 9))


def draw_hearts(screen, current, maximum, x, y, pulse=False):
    """Keep all health slots visible, including bonus hearts."""
    size = min(23, 228 // max(1, maximum) - 4)
    for index in range(maximum):
        draw_heart(screen, x + index * (size + 4), y,
                   index < current, size, pulse and index < current)


def draw_pickle(screen, position, color="#78ad49", scale=1, spoiled=False, face=False, angle=0):
    """A rounded, bumpy pickle sprite; rotate for falling pickle weather."""
    x, y = map(int, position)
    sprite = pygame.Surface((36, 48), pygame.SRCALPHA)
    pygame.draw.rect(sprite, "#29452b", (7, 3, 22, 42), border_radius=12)
    pygame.draw.rect(sprite, color, (9, 5, 18, 38), border_radius=10)
    pygame.draw.ellipse(sprite, "#d2e6a0", (11, 8, 5, 17))
    for bx, by in ((23,12),(19,21),(13,31),(23,35)):
        pygame.draw.circle(sprite, "#3f6d32", (bx,by), 2)
    if spoiled:
        pygame.draw.line(sprite, "#ff8778", (11,17), (25,31), 3)
        pygame.draw.line(sprite, "#ff8778", (25,17), (11,31), 3)
    elif face:
        for bx in (14,22):
            pygame.draw.circle(sprite, INK, (bx,21), 2)
        pygame.draw.arc(sprite, INK, (14,23,8,7), math.pi, math.tau, 2)
    if angle:
        sprite = pygame.transform.rotate(sprite, angle)
    if scale != 1:
        sprite = pygame.transform.smoothscale(sprite, (max(1, round(sprite.get_width()*scale)), max(1, round(sprite.get_height()*scale))))
    screen.blit(sprite, sprite.get_rect(center=(x,y)))


PICKLE_COLORS = ("#73ad49", "#6a9dbb", "#e5bc49", "#e48b4c", "#b57eca", "#67754c")


def draw_berry(screen, position, kind, scale=1, pickle_mode=None, count=1):
    # Draw separate fruits, not a number label, so a bundle is immediately readable.
    if kind != SPOILED_BERRY and count in (2, 3):
        x,y = position
        offsets = ((-9, 0), (9, 0)) if count == 2 else ((0,-9),(-9,5),(9,5))
        for dx,dy in offsets:
            draw_berry(screen,(x+dx*scale,y+dy*scale),kind,scale*.86,pickle_mode,1)
        return
    if pickle_mode == "everything" or (pickle_mode == "spoiled" and kind == SPOILED_BERRY):
        draw_pickle(screen, position, PICKLE_COLORS[kind], scale*.74, kind == SPOILED_BERRY)
        return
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


def draw_magic_berry(screen, position, kind, pulse=0, pickle_mode=None):
    if pickle_mode == "everything":
        x, y = map(int, position)
        color = MAGIC_BERRIES[kind][0]
        pygame.draw.circle(screen, color, (x,y), 22 + int(2*math.sin(pulse*5)), 2)
        draw_pickle(screen, position, color, .9)
        symbol = {"Clock":"T", "Heart":"H", "Rainbow":"2x", "Frozen":"F",
                  "Magnet":"M", "Shield":"S", "Speed":"Z", "Golden":"$",
                  "Purifying":"+", "Repellent":"R", "Combo":"C", "Mystery":"?"}[kind]
        image = pygame.font.Font(None, 22).render(symbol, True, INK)
        screen.blit(image, image.get_rect(center=(x,y)))
        return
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
    elif kind in ("Shield", "Speed", "Golden", "Purifying", "Repellent", "Combo"):
        symbol = {"Shield":"S", "Speed":"Z", "Golden":"$", "Purifying":"+", "Repellent":"R", "Combo":"C"}[kind]
        image = pygame.font.Font(None, 24).render(symbol, True, INK)
        screen.blit(image, image.get_rect(center=(x,y)))
    else:
        pygame.draw.arc(screen, INK, (x-6,y-9,12,12), -0.6, math.pi, 2)
        pygame.draw.line(screen, INK, (x+5,y-2),(x,y+4),2)
        pygame.draw.circle(screen, INK, (x,y+8),2)


def draw_bear(screen, position, accessory, character="Brown Bear", walk=0, pickle_mode=None):
    if pickle_mode == "everything":
        x,y = map(int, position)
        pygame.draw.ellipse(screen, "#38452b", (x-24,y+22,48,9))
        for side in (-1,1):
            pygame.draw.circle(screen, "#345e31", (x+side*15,y-23), 8)
            pygame.draw.ellipse(screen, "#345e31", (x+side*10-6,y+19+int(math.sin(walk)*3*side),12,10))
        draw_pickle(screen, position, "#8cbd56", 1.45, face=True)
        if accessory:
            pygame.draw.rect(screen, GOLD, (x-14,y+14,28,5), border_radius=2)
        return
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

    elif accessory == "Pyramid Hat":
        pygame.draw.polygon(screen, "#d9ae50", [(x-23,y-25),(x-3,y-57),(x+9,y-25)])
        pygame.draw.polygon(screen, "#b18439", [(x-3,y-57),(x+25,y-29),(x+9,y-25)])
        for h in (7,14,21):
            pygame.draw.line(screen, "#99712c", (x-23+h*0.62,y-25-h),(x+9-h*.38,y-25-h),1)
    elif accessory in ("Flower Crown", "Sakura Crown", "Tropical Flower"):
        for dx in (-15,-7,1,9,17):
            pygame.draw.circle(screen, "#f4b6cb", (x+dx,y-28+abs(dx)//5),5)
            pygame.draw.circle(screen, GOLD,(x+dx,y-28+abs(dx)//5),2)
    elif accessory in ("Legendary Crown","Flame Crown","Candy Crown","Crystal Tiara"):
        color = {"Flame Crown":"#ef7950","Candy Crown":"#ef93ce","Crystal Tiara":"#9de9ee"}.get(accessory,GOLD)
        pygame.draw.polygon(screen,color,[(x-19,y-25),(x-21,y-40),(x-9,y-33),(x,y-46),(x+9,y-33),(x+21,y-40),(x+19,y-25)])
    elif accessory in ("Snow Goggles","Sunglasses"):
        for dx in (-9,9):
            pygame.draw.rect(screen,"#344a60",(x+dx-8,y-17,16,11),border_radius=4)
        pygame.draw.line(screen,GOLD,(x-2,y-12),(x+2,y-12),2)
    elif accessory in ("Top Hat","Expedition Hat","Rain Hat","Mushroom Hat","Witch Hat","Astronaut Helmet"):
        color={"Top Hat":"#38323f","Expedition Hat":"#b38b52","Rain Hat":"#e8c556","Mushroom Hat":"#d75c65","Witch Hat":"#674c91","Astronaut Helmet":"#c7dfe9"}[accessory]
        if accessory == "Witch Hat":
            pygame.draw.polygon(screen,color,[(x-18,y-27),(x+3,y-57),(x+13,y-27)])
        else:
            pygame.draw.rect(screen,color,(x-17,y-44,34,19),border_radius=8)
        pygame.draw.ellipse(screen,color,(x-25,y-30,50,8))
    elif accessory in ("Butterfly Wings","Cloud Wings","Angel Wings","Magical Cape","Celestial Cape","Berry Backpack","Fox Tail"):
        color={"Butterfly Wings":"#d6a0e8","Cloud Wings":"#c5e5f5","Angel Wings":"#f2f2e8","Magical Cape":"#a793da","Celestial Cape":"#7776ca","Berry Backpack":"#a77e51","Fox Tail":"#d78c51"}[accessory]
        for dx in (-23,23):
            pygame.draw.ellipse(screen,color,(x+dx-7,y+2,14,24))
    elif accessory:
        color={"Bow Tie":"#e583a6","Lucky Clover":"#6ec879","Moon Pendant":"#b8c9ee","Shield Pendant":"#8db5d7"}.get(accessory,GOLD)
        pygame.draw.line(screen,color,(x-12,y+8),(x,y+19),2)
        pygame.draw.line(screen,color,(x+12,y+8),(x,y+19),2)
        pygame.draw.circle(screen,color,(x,y+20),5)


def draw_fox(screen, position, facing=1, walk=0, stolen_kind=None, variant="Sneaky Fox", pickle_mode=None):
    if pickle_mode == "everything":
        x,y = map(int, position)
        scale = FOX_VARIANTS[variant][0]
        color = {"Sneaky Fox":"#6e9c38", "Swift Fox":"#a6b84b",
                 "Shadow Fox":"#487047", "Tiny Bandit Fox":"#83b34d"}[variant]
        draw_pickle(screen, (x-facing*20*scale,y+7*scale), color, scale*.8, angle=60*facing)
        for side in (-1,1):
            pygame.draw.polygon(screen, "#345e31", [(x+side*4*scale,y-15*scale),(x+side*13*scale,y-29*scale),(x+side*16*scale,y-13*scale)])
        draw_pickle(screen, position, color, 1.23*scale, face=True)
        if variant == "Tiny Bandit Fox":
            w, h = max(3, round(20*scale)), max(2, round(6*scale))
            pygame.draw.rect(screen, INK, (x-w//2,y-h//2,w,h), border_radius=1)
            for dx in (-max(1,w//4),max(1,w//4)):
                pygame.draw.circle(screen, CREAM, (x+dx,y), 1)
        if stolen_kind is not None:
            draw_berry(screen, (x+facing*18*scale,y+8), stolen_kind[0], .65*scale, pickle_mode, stolen_kind[1])
        return
    if variant != "Sneaky Fox":
        sprite = pygame.Surface((110, 100), pygame.SRCALPHA)
        draw_fox(sprite, (55, 48), facing, walk, stolen_kind)
        if variant in ("Swift Fox", "Shadow Fox"):
            tint = (225, 155, 145, 255) if variant == "Swift Fox" else (125, 115, 180, 255)
            sprite.fill(tint, special_flags=pygame.BLEND_RGBA_MULT)
        if variant == "Tiny Bandit Fox":
            y = 48 - int(abs(math.sin(walk)) * 3)
            pygame.draw.rect(sprite, "#23242d", (37, y-17, 36, 10), border_radius=4)
            pygame.draw.polygon(sprite, "#23242d", [(55-facing*17,y-15),(55-facing*29,y-23),(55-facing*24,y-9)])
            for side in (-1, 1):
                pygame.draw.ellipse(sprite, "#efa552", (55+side*9-4,y-15,8,6))
                pygame.draw.circle(sprite, INK, (55+side*9,y-12), 2)
        scale = FOX_VARIANTS[variant][0]
        sprite = pygame.transform.smoothscale(sprite, (round(110*scale), round(100*scale)))
        screen.blit(sprite, (round(position[0]-55*scale), round(position[1]-48*scale)))
        if variant == "Tiny Bandit Fox":
            # Keep the eye bandana readable even at its new microscopic scale.
            x,y = map(round, position)
            pygame.draw.rect(screen, "#23242d", (x-4,y-5,8,3), border_radius=1)
            for dx in (-2,2):
                pygame.draw.circle(screen, "#f5d4a0", (x+dx,y-4), 1)
        return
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
        draw_berry(screen, (nose_x + facing*13, y+7), stolen_kind[0], .65, count=stolen_kind[1])


class Game:
    def __init__(self, save_path=SAVE_PATH):
        pygame.display.set_mode((WIDTH, HEIGHT))
        self.screen = pygame.Surface((WIDTH, HEIGHT))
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
        self.dev_bundle_size = 1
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
        self.map_view = "chapters"
        self.map_chapter = 0
        self.map_chapter_page = 0
        self.map_region = 0
        self.map_level_page = 0
        self.map_focus_level = None
        self.map_search_text = ""
        self.map_search_active = False
        self.map_search_error = ""
        self.shop_page = 0
        self.shop_department = "Upgrades"
        self.skill_branch = "Forager"
        self.skill_reset_pending = False
        self.achievement_page = 0
        self.endless = False
        self.mode = "adventure"
        self.secret_id = None
        self.secret_reward = 0
        self.endless_round = 0
        self.level = 1
        self.phone = window.phoneControls
        self.phone_active = False
        self.portrait = False
        self.field = FIELD.copy()
        self.touch_target = None
        self.phone_rows = []
        self.phone_snapshot = None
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
        self.reset_atlas()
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
                self.warning = "Progress is in memory. Check the save folder permissions."

    def show(self, state):
        # Compatibility: any old Skill Trees shortcut now leads into the shop.
        if state == "skills":
            self.select_department("Skill Trees")
            state = "shop"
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
        if self.state == "map" and state != "map":
            self.map_search_active = False
        if state == "shop" and self.state != "shop":
            self.shop_return = self.state
            self.skill_reset_pending = False
            pending = self.saved["pending_shop"]
            if self.is_chapter_end(pending) and self.skill_can_spend():
                # hehe: make skill points hard to forget at the end of a chapter.
                self.select_department("Skill Trees")
                self.skill_branch = self.first_spendable_branch()
        elif state != "shop":
            self.skill_reset_pending = False
        self.state = state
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
        self.reset_atlas()
        self.shop_page = 0
        self.shop_department = "Upgrades"
        self.skill_branch = "Forager"
        self.skill_reset_pending = False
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

    def secret_eligible(self, anchor):
        trail = SECRET_TRAILS.get(anchor)
        return bool(trail and anchor in self.saved["completed_levels"] and
                    self.saved["selected_bear"] == trail[0] and trail[0] in self.saved["owned_bears"])

    def start_secret(self, anchor):
        # The same requirement applies to the map, journal and every replay.
        if self.secret_eligible(anchor):
            self.start_level(anchor, mode="secret")
            return self.state == "level_intro" and self.mode == "secret"
        return False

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
        if mode == "secret" and (endless or not self.secret_eligible(level)):
            return
        self.secret_id = level if mode == "secret" else None
        self.secret_reward = 0
        self.focus_paused = False
        self.mode = "endless" if endless else mode
        self.mercy_triggered = False
        self.mercy_popup = False
        if self.mode == "adventure" and self.dev_backup is None:
            if self.saved["mercy_level"] != level:
                self.saved["mercy_level"] = level
                self.saved["mercy_failures"] = 0
                self.save()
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
        self.biome = biome_for(level)
        self.pickle_mode = PICKLE_LEVELS.get(level) if self.mode == "adventure" else None
        self.map_half = ((level - 1) % 10) // 5
        if self.mode in ("adventure", "secret"):
            self.atlas_go_to_level(level)
        # Level numbers start at 1, but list positions start at 0.
        _, self.target, self.remaining = LEVELS[level - 1]
        if self.secret_id is not None:
            bear, name, self.target, self.remaining, kind, required, label, _, _, _ = SECRET_TRAILS[self.secret_id]
            self.finale = (name, kind, required, label)
        owned = self.saved["upgrades"]
        _, time_factor, score_factor, hearts = DIFFICULTIES[self.saved["difficulty"]]
        self.remaining *= time_factor
        self.target = round(self.target * score_factor)
        if endless:
            self.target = round((2400 + self.endless_round * 350) * score_factor)
            self.remaining = max(35, 75 - self.endless_round) * time_factor
        # Standalone modes use their own time rules.
        if self.mode in ("adventure", "endless", "secret"):
            self.remaining += 5 * (self.saved["selected_bear"] == "Royal Bear") + 3 * (self.saved["equipped_accessory"] == "Pocket Watch")
        if self.mode == "speed":
            self.remaining = 30.0
        elif self.mode in ("relaxation", "survival"):
            self.remaining = float("inf")
        if self.mode in ("adventure", "endless", "secret"):
            self.remaining += self.upgrade_rank("Time Keeper")
        self.initial_time = self.remaining
        self.timer_bar_capacity = self.remaining
        self.hearts = hearts + int(self.saved["selected_bear"] == "Panda")
        if self.mode == "survival":
            self.hearts = 3 + int(self.saved["selected_bear"] == "Panda")
        self.hearts += self.upgrade_rank("Healthy Bear")
        self.skill_second_chance = False
        self.skill_emergency = False
        self.skill_bandit = False
        self.skill_slow = 0.0
        self.initial_hearts = self.hearts
        self.poison_shield = "Poison Shield" in owned
        self.guardian = "Guardian Charm" in owned
        self.invulnerable = 0
        self.velocity = pygame.Vector2()
        self.combo = 0
        self.combo_timer = 0
        self.magic_berry = None
        self.magic_spawn_timer = self.next_magic_spawn()
        self.magic_effects = {kind: 0.0 for kind, row in MAGIC_BERRIES.items() if row[2] > 0}
        self.magic_capacity = self.magic_effects.copy()
        self.magic_notice = ""
        self.magic_notice_timer = 0
        self.hazard_alert_queue = []
        self.hazard_alert_seen = set()
        self.hazard_alert_timer = 0.0
        self.hazard_timer = 4
        self.hazard = None
        self.hazard_cooldown = 0
        self.berry_age = {}
        self.ice_directions = {}
        self.spoiled_cooldown = 0.0
        self.cursed_berries = {}  # Berry identity -> warning time remaining.
        minimum, chance, self.cursed_limit = CURSED_RULES[self.saved["difficulty"]]
        self.cursed_round = (self.mode in ("adventure", "endless", "secret", "survival")
                             and level >= minimum and random.random() < chance)
        self.cursed_notice = 3.0 if self.cursed_round else 0.0
        if self.cursed_round:
            self.audio.play("curse_warning", self.saved)
        self.obstacles = []
        self.foxes = []
        self.bandit_notice = 0.0
        self.dev_fox = False
        self.fox_bump_cooldown = 0.0
        self.fox_knockback_time = 0.0
        self.fox_knockback = pygame.Vector2()
        if self.biome >= 5 and self.mode != "relaxation":
            for index in range(min(5, self.biome - 3)):
                x = self.field.left + 125 + index * 120
                y = self.field.top + (95 if index % 2 == 0 else 325)
                self.obstacles.append(pygame.Rect(x, y, 55, 65))

        self.multiplier = 1 + .03 * self.upgrade_rank("Berry Basket")
        self.speed = 270 * (1 + .03 * self.upgrade_rank("Swift Paws"))
        if self.saved["selected_bear"] == "Black Bear": self.speed *= 1.10
        if self.saved["equipped_accessory"] == "Angel Wings": self.speed *= 1.05
        self.position = pygame.Vector2(self.field.center)
        if any(rect.inflate(34, 34).collidepoint(self.position) for rect in self.obstacles):
            self.position = pygame.Vector2(self.field.centerx, self.field.top + 50)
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
        availability = SPAWN_DIFFICULTY[self.saved["difficulty"]] if self.mode in ("adventure", "endless", "secret") else 1.0
        if self.secret_id is not None:
            starting, interval, limit = max(28, starting), min(.75, interval), max(44, limit)
        self.spawn_interval = interval / availability
        self.berry_limit = max(1, round(limit * availability))
        for _ in range(min(self.berry_limit, round(starting * availability))):
            self.spawn_berry()
        if self.pickle_mode == "spoiled" and not self.spoiled_count() and self.berries:
            position, _, _ = self.berries[-1]
            self.berries[-1] = (position, SPOILED_BERRY, 1)
        if self.secret_id == 171:
            self.add_fox("Tiny Bandit Fox")  # Place the tiny resident before any other foxes.
        self.prepare_foxes()
        if self.pickle_mode == "everything" and not self.foxes:
            self.add_fox("Sneaky Fox")
        self.make_scene(self.page)
        self.forecast_page = 0
        self.show("level_intro")

    def resize_round(self):
        """Use the available phone height for the meadow and keep a round alive on rotation."""
        height = int(getattr(self.phone, "portraitHeight", 0) or 0) if self.phone and self.state == "play" and not self.dev_open else 0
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
        if self.state != "play":
            return

        def remap(point):
            return (self.field.left + (point[0] - old.left) * self.field.width / old.width,
                    self.field.top + (point[1] - old.top) * self.field.height / old.height)

        # Keep the original vectors so berry age and curse tracking retain their keys.
        points = [self.position]
        for fox in self.foxes:
            points.extend((fox["competitor"], fox["fox_escape_target"]))
            fox["fox_trail"].clear()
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

    def begin_prepared_level(self):
        if self.state == "level_intro":
            if self.mode == "secret":
                if not self.secret_eligible(self.secret_id):
                    self.show("map")
                    return
                if self.secret_id not in self.saved["secret_discovered"]:
                    self.saved["secret_discovered"].append(self.secret_id)
                    self.save()
            self.focus_paused = False
            self.show("play")
            self.bandit_notice = 4.0 if any(f["variant"] == "Tiny Bandit Fox" for f in self.foxes) else 0.0
            if self.bandit_notice and BANDIT_ACHIEVEMENT not in self.saved["achievements"]:
                self.saved["achievements"].append(BANDIT_ACHIEVEMENT)
                self.saved["coins"] += 500
                self.audio.play("fox_steal", self.saved)
                self.save()
            for name in sorted({f["variant"] for f in self.foxes} - {"Tiny Bandit Fox"}):
                self.queue_hazard_alert(name, name + (" is stealing pickles!" if self.pickle_mode == "everything" else " is stealing berries!"), "#ffcf68")
            if self.biome in (6, 10, 15):
                self.queue_hazard_alert("Weather alert", "Strong weather can push and slow your bear.", "#a5d8ed")
            if self.bandit_notice:
                self.queue_hazard_alert("Mysterious visitor", "Something tiny and suspicious is here... hehe", GOLD, priority=True)
            self.clock.tick()

    # HAZARD FORECAST AND ALERTS
    # hehe: we warned them about the foxes this time.
    def hazard_forecast(self):
        """Report the prepared round, not a second random roll. Keep the Bandit secret."""
        rows = []
        def add(name, severity, description, tip, ready=False):
            rows.append((name, severity, description, tip, ready))
        page = self.biome
        bear = self.saved["selected_bear"]
        accessory = self.saved["equipped_accessory"]
        owned = self.saved["upgrades"]
        if page == 2:
            add("Slippery ice", "Moderate", "Berries slide; the bear may drift.", "Polar Bear, Snow Goggles or Steady Paws", bear == "Polar Bear" or accessory == "Snow Goggles" or self.upgrade_rank("Steady Paws") > 0)
        if page in (6, 10, 15):
            add("Strong weather", "Moderate", "Movement slows and wind pushes sideways.", "Weather Cloak", "Weather Cloak" in owned)
        if page in (4, 9, 16, 18, 19):
            add("Darkness", "Moderate", "Visibility is limited outside your light.", "Moon Bear, Woodland Lantern or Night Vision", bear == "Moon Bear" or accessory == "Woodland Lantern" or self.upgrade_rank("Night Vision") > 0)
        if self.obstacles:
            add("Solid obstacles", "Low", "Objects block movement; go around them.", "Leave room to turn around.")
        if self.mode != "relaxation" and page in (6, 7, 8, 9, 10, 13, 16, 18, 19):
            add("Hazard strikes", "High", "Leave yellow warning circles before they strike.", "Panda, Healthy Bear or Second Chance", bear == "Panda" or self.upgrade_rank("Healthy Bear") > 0 or self.has_skill("Second Chance"))
        if self.mode == "survival" or (self.mode not in ("relaxation", "speed") and self.level >= FIRST_SPOILED_LEVEL):
            spoiled_name = "Spoiled pickles" if self.pickle_mode in ("spoiled", "everything") else "Spoiled berries"
            detail = "Costs points on contact." if self.level < 31 else "Costs points and may damage health."
            add(spoiled_name, "Moderate", detail, "Poison Shield or Protective Fur", "Poison Shield" in owned or self.upgrade_rank("Protective Fur") > 0)
        if self.cursed_round:
            add("Cursed pickles" if self.pickle_mode in ("spoiled", "everything") else "Cursed berries", "High", "Some spoiled pickups can wake up and chase you.", "Shadow Bear, Curse Protection or Curse Breaker", bear == "Shadow Bear" or self.upgrade_rank("Curse Protection") > 0 or self.has_skill("Curse Breaker"))
        for variant in ("Sneaky Fox", "Swift Fox", "Shadow Fox"):
            count = sum(f["variant"] == variant for f in self.foxes)
            if count:
                description = {"Sneaky Fox": "Steals fresh berries.", "Swift Fox": "Steals berries and moves faster.", "Shadow Fox": "Targets valuable berries."}[variant]
                if self.pickle_mode == "everything":
                    description = description.replace("berries", "pickles")
                add(f"{variant} x{count}", "Moderate" if variant == "Sneaky Fox" else "High", description, "Sloth Bear, Heavy Paws or Gentle Landing", bear == "Sloth Bear" or self.upgrade_rank("Heavy Paws") > 0 or self.has_skill("Gentle Landing"))
        if page in (4, 8, 9, 11, 12, 13, 15, 18, 19):
            add("Moving berries", "Low", "Fresh berries drift sideways.", "Approach moving berries carefully.")
        # Rain, falling leaves and snow are decorative in other regions.
        if page in (0, 1):
            add("Rain / leaves" if page == 1 else "Rain", "Low", "Decorative weather may appear.", "No special equipment needed.")
        if self.pickle_mode == "rain":
            add("Pickle rain", "Low", "Pickles are falling from the sky. Decorative only!", "No umbrella required, hehe.")
        elif self.pickle_mode == "everything":
            add("Pickle takeover", "Low", "Even your bear is a pickle. Collect colorful ones!", "Avoid pickles with red X marks.")
        # Future bees, portals and bosses can add rows here once implemented.
        return rows

    def queue_hazard_alert(self, key, message, color, priority=False):
        if not self.saved.get("hazard_alerts", True) or key in self.hazard_alert_seen:
            return
        self.hazard_alert_seen.add(key)
        item = (key, message, color)
        if priority:
            self.hazard_alert_queue.insert(0, item)
            self.hazard_alert_timer = 0.0
        else:
            self.hazard_alert_queue.append(item)

    def tick_hazard_alerts(self, elapsed):
        if self.hazard_alert_queue:
            self.hazard_alert_timer += elapsed
            if self.hazard_alert_timer >= 3.0:
                self.hazard_alert_queue.pop(0)
                self.hazard_alert_timer = 0.0

    def draw_hazard_alert(self):
        if not self.saved.get("hazard_alerts", True) or not self.hazard_alert_queue:
            return
        title, message, color = self.hazard_alert_queue[0]
        if self.portrait:
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (8, 104, 444, 60), border_radius=8)
            self.forecast_text(title, 230, 108, 420, 24, color, True)
            self.forecast_text(message, 230, 136, 420, 20, CREAM, True)
            return
        y = 220 - int(58 * max(0, 1 - self.hazard_alert_timer / .25))
        pygame.draw.rect(self.screen, UI_COLORS["Panel"], (150, y, 500, 58), border_radius=9)
        pygame.draw.rect(self.screen, color, (150, y, 500, 58), 2, border_radius=9)
        self.text(title.upper(), 400, y+5, 24, color, center=True)
        self.text(message, 400, y+31, 20, center=True)

    # hehe: warnings can be cute too.
    def forecast_text(self, value, x, y, width, size=22, color=CREAM, center=False):
        # Fit labels to their cards without clipping or changing the global font.
        while True:
            if size not in self.fonts:
                self.fonts[size] = pygame.font.Font(None, size)
            if self.fonts[size].size(value)[0] <= width or size <= 14:
                break
            size -= 1
        self.text(value, x, y, size, color, center)

    def forecast_icon(self, name, x, y, color):
        pygame.draw.circle(self.screen, "#35453b", (x, y), 25)
        if "pickle" in name.lower():
            draw_pickle(self.screen, (x,y), "#67754c" if "Spoiled" in name else "#83b34d", 1.1, "Spoiled" in name)
        elif "Fox" in name:
            sprite = pygame.Surface((110, 100), pygame.SRCALPHA)
            draw_fox(sprite, (55, 48), variant=name.split(" x")[0], pickle_mode=self.pickle_mode)
            self.screen.blit(pygame.transform.smoothscale(sprite, (58, 53)), (x-29, y-26))
        elif "berries" in name.lower():
            kind = SPOILED_BERRY if name in ("Spoiled berries", "Cursed berries") else 0
            draw_berry(self.screen, (x, y), kind, 1.5)
            if name == "Cursed berries":
                pygame.draw.circle(self.screen, "#ca96e9", (x,y), 22, 2)
        elif name == "Slippery ice":
            for angle in (0, math.pi/3, 2*math.pi/3):
                dx, dy = int(18*math.cos(angle)), int(18*math.sin(angle))
                pygame.draw.line(self.screen, "#a5d8ed", (x-dx,y-dy), (x+dx,y+dy), 3)
        elif name == "Darkness":
            pygame.draw.circle(self.screen, "#f2d18b", (x,y), 17)
            pygame.draw.circle(self.screen, "#35453b", (x+8,y-7), 15)
        elif name in ("Strong weather", "Rain", "Rain / leaves"):
            for i in range(3):
                pygame.draw.line(self.screen, "#a5d8ed", (x-16+i*8,y-12), (x-23+i*8,y+12), 3)
        else:
            pygame.draw.polygon(self.screen, color, [(x,y-19),(x-20,y+16),(x+20,y+16)], 3)
            self.text("!", x, y-9, 24, color, center=True)

    def draw_forecast_card(self, row, x, y, width, height):
        name, severity, detail, tip, ready = row
        color = {"Low":"#96bd79", "Moderate":"#e9b16e", "High":"#ef8b80"}[severity]
        rect = pygame.Rect(x,y,width,height)
        pygame.draw.rect(self.screen, UI_COLORS["Panel"], rect, border_radius=12)
        pygame.draw.rect(self.screen, color, rect, 2, border_radius=12)
        self.forecast_icon(name, x+34, y+35, color)
        self.forecast_text(name, x+67, y+9, width-81, 26)
        self.text(severity.upper(), x+67, y+35, 18, color)
        self.forecast_text(detail, x+12, y+65, width-24, 23)
        pygame.draw.line(self.screen, "#4a6052", (x+12,y+89),(x+width-12,y+89))
        label = "Active protection available" if ready else "Preparation tip"
        self.text(label, x+12, y+96, 19, "#96d48a" if ready else GOLD)
        self.forecast_text(tip, x+12, y+116, width-24, 20, "#b8d3ad")

    def draw_level_intro(self):
        names = {"relaxation": "Relaxation Mode", "speed": "Speed Run", "survival": "Survival Mode"}
        title = names.get(self.mode, f"Endless round {self.endless_round}" if self.endless else f"Level {self.level}")
        if self.mode == "secret":
            self.header("Hidden trail", SECRET_TRAILS[self.secret_id][1] + "  |  " + self.saved["selected_bear"])
        else:
            self.header(title, REGIONS[self.page][0])
        pygame.draw.rect(self.screen, UI_COLORS["Panel"], (35,110,730,118), border_radius=12)
        if self.mode in ("adventure", "endless", "secret"):
            self.text(f"{self.target:,}", 218, 118, 34, center=True)
            self.text("Required points", 218, 150, 20, center=True)
            self.text(f"{self.initial_time:.2f}s", 582, 118, 34, center=True)
            self.text("Time limit", 582, 150, 20, center=True)
            pygame.draw.line(self.screen,"#4a6052",(400,119),(400,168))
        else:
            objective = {"speed":"Collect maximum points in 30 seconds", "survival":"Survive as long as possible", "relaxation":"Collect at your own pace - no timer or damage"}.get(self.mode, "Collect berries")
            self.forecast_text(objective,400,130,690,28,center=True)
        if self.finale:
            name, kind, required, objective = self.finale
            pygame.draw.line(self.screen,"#4a6052",(50,174),(750,174))
            self.forecast_text(("SECRET CHALLENGE: " if self.mode == "secret" else "REGIONAL FINALE: ") + name,400,178,700,24,GOLD,True)
            self.forecast_text(f"{objective}: {required}  |  Complete both goals to win",400,202,700,22,center=True)
        else:
            self.text("Difficulty: " + DIFFICULTIES[self.saved["difficulty"]][0], 400, 190, 23, GOLD, center=True)
        rows = self.hazard_forecast()
        self.text("Watch Out!" if rows else "Hazard Forecast", 35, 237, 30, GOLD)
        self.text(f"{len(rows)} hazard" + ("s" if len(rows)!=1 else ""), 765-100, 243, 21)
        page_count = max(1, math.ceil(len(rows)/4))
        self.forecast_page = min(getattr(self, "forecast_page", 0), page_count-1)
        visible = rows[self.forecast_page*4:self.forecast_page*4+4]
        # Compact cards: one wide card, or a two-column grid.
        for i, row in enumerate(visible):
            width = 730 if len(visible)==1 else 358
            self.draw_forecast_card(row, 35+(i%2)*372, 271+(i//2)*143, width, 137)
        if not rows:
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (35,271,730,115), border_radius=12)
            self.text("Clear Skies!",400,291,34,"#96d48a",center=True)
            self.text("No special hazards in this prepared round.",400,335,24,center=True)
        if page_count > 1:
            self.button("<", (55,560,44,26), lambda: self.change_forecast_page(-1), 20)
            self.button(">", (701,560,44,26), lambda: self.change_forecast_page(1), 20)
            self.text(f"Warnings {self.forecast_page+1}/{page_count}",400,563,20,center=True)
        self.button("Start Level", (180,594,300,34), self.begin_prepared_level, 26)
        self.button("Back", (500,594,120,34), self.cancel_level_intro, 24)

    def change_forecast_page(self, direction):
        count = max(1, math.ceil(len(self.hazard_forecast())/4))
        self.forecast_page = (self.forecast_page + direction) % count

    def cancel_level_intro(self):
        self.show("map" if self.mode in ("adventure", "secret") else "modes")

    def pause_game(self):
        if self.state == "play":
            self.focus_paused = True

    def leave_paused_game(self):
        self.focus_paused = False
        self.finish(False, True)

    def spoiled_spawn_limit(self):
        # Reserve at least one regular spawn slot for a fresh berry.
        return min(SPOILED_BERRY_LIMITS[self.saved["difficulty"]], max(0, self.berry_limit - 1))

    def spoiled_count(self):
        # Cursed berries use the same kind as regular spoiled berries.
        return sum(kind == SPOILED_BERRY for _, kind, _ in self.berries)

    def spawn_berry(self):
        if len(self.berries) >= self.berry_limit:
            return
        weights = [berry[3] for berry in BERRIES]
        if self.saved["equipped_accessory"] == "Lucky Clover":
            for i in (2, 3, 4):
                weights[i] *= 1.15
        for i in (2, 3, 4):
            weights[i] *= 1 + .05 * self.upgrade_rank("Lucky Harvest")
        # Fresh berry rarity stays consistent; spoiled berries become more common.
        region = min(19, region_for(self.level))
        if self.mode == "survival":
            weights[SPOILED_BERRY] = min(35, 8 + int(self.mode_elapsed // 20) * 3)
        elif self.mode not in ("relaxation", "speed") and self.level >= FIRST_SPOILED_LEVEL:
            weights[SPOILED_BERRY] = SPOILED_SPAWN_WEIGHT + region * 2
        if self.finale and self.finale[1] == "rich" and (self.level > 100 or self.mode == "secret"):
            for i in (2,3,4):
                weights[i] *= 2
        if self.spoiled_cooldown > 0 or self.spoiled_count() >= self.spoiled_spawn_limit():
            weights[SPOILED_BERRY] = 0
        kind = random.choices(range(len(BERRIES)), weights)[0]
        count = berry_bundle_count(kind)
        radius = berry_radius(count)
        for _ in range(12):
            position = pygame.Vector2(random.randrange(self.field.left + 25, self.field.right - 25),
                                      random.randrange(self.field.top + 31, self.field.bottom - (55 if self.finale else 25)))
            if (position.distance_to(self.position) > MIN_SPAWN_DISTANCE and
                    all(position.distance_to(other) > radius + berry_radius(other_count)
                        for other, _, other_count in self.berries) and
                    not any(rect.inflate(2*radius, 2*radius).collidepoint(position) for rect in self.obstacles)):
                self.berries.append((position, kind, count))
                self.berry_age[id(position)] = 0
                if self.biome == 2:
                    self.ice_directions[id(position)] = random.choice((-1, 1))
                if kind == SPOILED_BERRY and self.spoiled_count() >= self.spoiled_spawn_limit():
                    self.spoiled_cooldown = SPOILED_BERRY_COOLDOWNS[self.saved["difficulty"]]
                if (kind == SPOILED_BERRY and self.cursed_round and
                        len(self.cursed_berries) < self.cursed_limit and
                        position.distance_to(self.position) > 85 and
                        random.random() < CURSED_SPAWN_CHANCE):
                    self.cursed_berries[id(position)] = CURSED_BERRY_WARNING
                return

    # RESULTS AND REWARDS
    # A clear unlocks the next level. The round's coins and best score are recorded here.
    def check_mercy(self, won, abandoned):
        """Offer automatic Cozy difficulty after repeated campaign losses."""
        self.mercy_triggered = False
        self.mercy_popup = False
        if self.mode != "adventure" or self.dev_backup is not None or abandoned:
            return
        if won or self.saved["difficulty"] == 0:
            self.saved["mercy_failures"] = 0
            return
        self.saved["mercy_failures"] += 1
        if self.saved["mercy_failures"] >= MERCY_ATTEMPTS:
            self.mercy_previous = DIFFICULTIES[self.saved["difficulty"]][0]
            self.saved["difficulty"] = 0  # Cozy
            self.saved["mercy_failures"] = 0
            self.mercy_triggered = True
            self.mercy_popup = True
            self.audio.play("mercy", self.saved)

    def finish(self, won, abandoned=False):
        if self.state != "play":
            return
        self.achievement = ""
        if not won and not abandoned:
            self.audio.play("loss", self.saved)
        if self.mode == "secret":
            self.won = won
            self.secret_reward = 0
            key = str(self.secret_id)
            if not abandoned:
                scores = self.saved["secret_best_scores"]
                scores[key] = max(scores.get(key, 0), self.score)
                self.saved["coins"] += self.round_coins
                if won:
                    times = self.saved["secret_best_times"]
                    times[key] = min(times.get(key, self.mode_elapsed), self.mode_elapsed)
                    if self.secret_id not in self.saved["secret_completed"]:
                        self.saved["secret_completed"].append(self.secret_id)
                        self.secret_reward = SECRET_TRAILS[self.secret_id][7]
                        self.saved["coins"] += self.secret_reward
                    self.audio.play("win", self.saved)
            self.save()
            self.show("map" if abandoned else "result")
            return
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
                window.berryScores.record(self.player_name, self.score)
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
        self.check_mercy(won, abandoned)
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
            scarf = REGION_SCARVES[self.page]
            if scarf not in self.saved["accessories"]:
                self.saved["accessories"].append(scarf)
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

    def upgrade_rank(self, name):
        return sum(f"{name} {rank}" in self.saved["upgrades"] for rank in range(1, 11))

    def buy_or_equip(self, item, accessory):
        name, price, required, _ = item
        owned = self.saved["accessories" if accessory else "upgrades"]
        if name in owned:
            if accessory:
                equipped = self.saved["equipped_accessory"]
                self.saved["equipped_accessory"] = None if equipped == name else name
                self.save()
            return
        if not accessory and RANK_PREREQUISITES.get(name) and RANK_PREREQUISITES[name] not in owned:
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

    def magic_value(self, kind, rank=None):
        low, high, unit = MAGIC_RANK_VALUES[kind]
        if rank is None: rank = self.upgrade_rank("Magic " + kind)
        value = low + (high-low)*rank/4
        return int(value) if kind in ("Heart", "Mystery") else value

    def activate_magic(self, kind, position):
        if kind not in self.available_magic() and not self.dev_backup:
            return
        self.finale_magic += 1
        if self.has_skill("Time Bubble"):
            self.skill_slow = 4.0
        if self.has_skill("Berry Decoy"):
            self.magic_effects["Repellent"] = max(3.0, self.magic_effects["Repellent"])
            self.magic_capacity["Repellent"] = self.magic_effects["Repellent"]
        collected = kind
        choices = [n for n in self.available_magic() if n != "Mystery"]
        effects = random.sample(choices, min(len(choices), int(self.magic_value("Mystery")))) if kind == "Mystery" else [kind]
        if effects and self.has_skill("Magic Echo") and random.random() < .15:
            effects += [random.choice(effects)]
        notices = []
        for kind in effects:
            value = self.magic_value(kind)
            if kind == "Clock":
                if self.mode not in ("adventure", "endless", "secret"): continue
                self.remaining += value
                self.timer_bar_capacity = max(self.timer_bar_capacity, self.remaining)
                notices.append(f"+{value:g}s")
            elif kind == "Heart":
                old = self.hearts
                self.hearts = min(self.initial_hearts, self.hearts + int(value) + int(self.saved["selected_bear"] == "Cherry Blossom Bear"))
                notices.append(f"+{self.hearts-old} hearts")
            elif kind == "Purifying":
                count = 0
                for index, (point, berry_kind, _) in enumerate(self.berries):
                    if berry_kind == SPOILED_BERRY and self.position.distance_to(point) <= value:
                        self.berries[index] = (point, random.randrange(5), 1)
                        self.cursed_berries.pop(id(point), None)
                        count += 1
                notices.append(f"Purified {count} berries")
            else:
                duration = value * (1.2 if self.saved["selected_bear"] == "Crystal Bear" else 1)
                duration += 3 if kind == "Frozen" and self.saved["selected_bear"] == "Blue Glacier Bear" else 0
                duration *= 1 + .05 * self.upgrade_rank("Magic Master")
                self.magic_effects[kind] = max(self.magic_effects[kind], duration)
                self.magic_capacity[kind] = self.magic_effects[kind]
                notices.append(kind)
        self.magic_notice = ", ".join(notices) or "Magic collected"
        self.magic_notice_timer = 2.5
        self.berry_burst(position, MAGIC_BERRIES[collected][0])
        self.audio.play("magic_" + collected, self.saved)

    def update_play(self, elapsed, movement_time):
        # Do not count frame overshoot beyond the actual timed deadline.
        if self.mode not in ("relaxation", "survival") and not self.dev_time:
            elapsed = min(elapsed, self.remaining)
        self.mode_elapsed += elapsed
        self.tick_hazard_alerts(elapsed)
        self.skill_slow = max(0, self.skill_slow - elapsed)
        self.spoiled_cooldown = max(0.0, self.spoiled_cooldown - elapsed)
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
        if not self.magic_effects["Combo"]:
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
            if mouse and (self.phone_active or pygame.mouse.get_focused()) and self.field.collidepoint(mouse):
                mouse_target = pygame.Vector2(mouse)
                # Match the bear's allowed center positions at the field edges.
                mouse_target.x = max(self.field.left + 25, min(self.field.right - 25, mouse_target.x))
                mouse_target.y = max(self.field.top + 39, min(self.field.bottom - 30, mouse_target.y))
                movement = mouse_target - self.position
        old_position = self.position.copy()
        speed = self.speed * (1.35 if self.magic_effects["Speed"] else 1)
        if self.biome in (6, 10, 15) and "Weather Cloak" not in owned:
            speed *= .82
        desired = movement.normalize() * speed if movement else pygame.Vector2()
        # Slow down near the cursor so the bear does not overshoot or jitter.
        if mouse_target is not None and movement_time > 0:
            if movement.length() <= 3:
                desired = pygame.Vector2()
            elif movement.length() < speed * movement_time:
                desired = movement / movement_time
        if self.biome == 2 and "Snow Boots" not in owned and self.saved["selected_bear"] != "Polar Bear":
            self.velocity = self.velocity.lerp(desired, min(1, movement_time * (5.33 if self.saved["equipped_accessory"] == "Snow Goggles" else 4) / (1 - .1 * self.upgrade_rank("Steady Paws"))))
        else:
            self.velocity = desired
        self.position += self.velocity * movement_time
        if self.biome in (6, 10, 15) and "Weather Cloak" not in owned:
            self.position.x += math.sin(self.animation_time) * 45 * movement_time
        self.keep_bear_in_field()
        if any(rect.inflate(34, 34).collidepoint(self.position) for rect in self.obstacles):
            self.position = old_position
            self.velocity.update(0, 0)
        self.fox_bump_cooldown = max(0, self.fox_bump_cooldown - elapsed)
        self.bandit_notice = max(0, self.bandit_notice - elapsed)
        for fox in self.foxes:
            fox["fox_trail"] = [(point, age + elapsed, angle) for point, age, angle in fox["fox_trail"]
                                if age + elapsed < FOX_TRAIL_LIFETIME]
        if self.fox_active():
            if self.fox_knockback_time > 0:
                # Knockback temporarily overrides movement, including mouse steering.
                self.position = old_position + self.fox_knockback * min(movement_time, self.fox_knockback_time)
                self.fox_knockback_time = max(0, self.fox_knockback_time - elapsed)
                self.keep_bear_in_field()
                if any(rect.inflate(34, 34).collidepoint(self.position) for rect in self.obstacles):
                    self.position = old_position.copy()
            for fox in self.foxes:
                self.load_fox(fox)
                self.resolve_fox_contact(old_position)
                self.store_fox(fox)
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

        magnet = 0
        if self.magic_effects["Magnet"]:
            magnet = max(magnet, MAGIC_MAGNET_RANGE)
        if self.saved["selected_bear"] == "Spirit Bear":
            magnet += 40
        magnet += 10 * self.upgrade_rank("Magnet Master")
        if self.saved["equipped_accessory"] == "Magical Cape":
            magnet *= 1.15
        # Loop over a copy so we can remove collected berries from the game list.
        for berry in self.berries.copy():
            position, kind, count = berry
            age = self.berry_age.get(id(position), 0) + elapsed
            self.berry_age[id(position)] = age
            # All regular berries persist until collected, stolen, or the round ends.
            # Age is retained for regional movement animation only.
            if id(position) in self.cursed_berries:
                self.update_cursed_berry(position, elapsed, movement_time)
            elif self.biome == 2 and not self.magic_effects["Frozen"] and not self.dev_freeze:
                self.slide_ice_berry(position, movement_time)
            elif kind != SPOILED_BERRY and self.biome in (4, 8, 9, 11, 12, 13, 15, 18, 19) and not self.magic_effects["Frozen"]:
                position.x = max(self.field.left + 25, min(self.field.right - 25,
                    position.x + math.sin(age * 2 + position.y) * 22 * movement_time))
            distance = self.position.distance_to(position)
            spoiled = kind == SPOILED_BERRY
            contact_radius = 30 + berry_radius(count) - berry_radius(1)
            if magnet and not spoiled and contact_radius < distance < magnet:
                pull = min(distance, MAGNET_SPEED * movement_time)
                position += (self.position - position) * (pull / distance)
                distance = self.position.distance_to(position)
            if distance <= contact_radius:
                self.berries.remove(berry)
                self.berry_age.pop(id(position), None)
                self.ice_directions.pop(id(position), None)
                cursed = id(position) in self.cursed_berries
                self.cursed_berries.pop(id(position), None)
                if cursed and self.has_skill("Curse Breaker") and random.random() < .25:
                    kind = random.randrange(5)
                    spoiled = False
                berry_points = berry_value(kind, count)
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
                    # A combo measures consecutive pickups, not the fruit count.
                    self.combo += 1
                    self.finale_combo = max(self.finale_combo, self.combo)
                    self.finale_types.add(kind)
                    self.finale_rich += count * int(kind in (2, 3, 4))
                    self.combo_timer = (2.875 if self.saved["selected_bear"] == "Cinnamon Bear" else 2.5) + .5 * self.upgrade_rank("Combo Master")
                    combo_bonus = min(MAX_COMBO_MULTIPLIER, 1 + (self.combo - 1) // 4 * .25)
                    magic_bonus = 2 if self.magic_effects["Rainbow"] else 1
                    bear_bonus = 1.15 if self.saved["selected_bear"] == "Galaxy Bear" else 1.10 if kind == 2 and self.saved["selected_bear"] == "Sun Bear" else 1
                    points = round(berry_points * self.multiplier * combo_bonus * magic_bonus * bear_bonus)
                    if self.has_skill("Nature's Blessing") and random.random() < .10:
                        points *= 2
                    if self.has_skill("Magic Fusion") and sum(v > 0 for v in self.magic_effects.values()) >= 2:
                        points = round(points * 1.10)
                    if self.has_skill("Enchanted Harvest") and self.magic_berry is None and self.available_magic() and random.random() < .03:
                        self.magic_spawn_timer = 0
                    # Coin rewards follow the order of the five fresh berries.
                    coins = (2, 3, 5, 7, 10)[kind] * count * (2 if self.magic_effects["Golden"] else 1)
                    coin_bonus = .25 if self.saved["selected_bear"] == "Golden Bear" else 0
                    coin_bonus += {"Berry Backpack": .05, "Legendary Crown": .10}.get(self.saved["equipped_accessory"], 0)
                    if self.biome == 10 and self.saved["equipped_accessory"] == "Pyramid Hat":
                        coin_bonus += .15
                    coin_bonus += .03 * self.upgrade_rank("Golden Touch")
                    if coin_bonus:
                        self.coin_fraction += coins * coin_bonus
                        bonus = int(self.coin_fraction)
                        coins += bonus
                        self.coin_fraction -= bonus
                    self.mode_berries += count
                    if self.mode == "relaxation":
                        self.round_coins = min(40, self.round_coins + count)
                    else:
                        self.round_coins += coins
                self.score = max(0, self.score + points)
                self.messages.append((position, points, 0))
                self.berry_burst(position, BERRIES[kind][1])
                self.audio.play(kind, self.saved)
                if self.mode in ("adventure", "endless", "secret") and self.goal_complete():
                    self.finish(True)
                    return
        # Time and magic objectives can complete without a regular berry pickup.
        if self.mode in ("adventure", "endless", "secret") and self.goal_complete():
            self.finish(True)

    def slide_ice_berry(self, position, movement_time):
        """Move horizontally, bouncing at the field edges without expiring."""
        key = id(position)
        if key not in self.ice_directions:
            self.ice_directions[key] = random.choice((-1, 1))
        direction = self.ice_directions[key]
        left, right = self.field.left + 25, self.field.right - 25
        # Reflect overshoot, including unusually large developer speed steps.
        x = max(left, min(right, position.x))
        x += direction * ICE_BERRY_SPEEDS[self.saved["difficulty"]] * movement_time
        while x < left or x > right:
            if x < left:
                x = 2 * left - x
                direction = 1
            elif x > right:
                x = 2 * right - x
                direction = -1
        if x == left:
            direction = 1
        elif x == right:
            direction = -1
        position.x = x
        self.ice_directions[key] = direction

    def update_cursed_berry(self, position, elapsed, movement_time):
        """Warn nearby players, then pursue them until they leave detection range."""
        if self.magic_effects["Frozen"] or self.dev_freeze:
            return
        key = id(position)
        delta = self.position - position
        distance = delta.length()
        if distance > CURSED_BERRY_DETECTION * (.7 if self.saved["selected_bear"] == "Shadow Bear" else 1) * (1 - .07 * self.upgrade_rank("Curse Protection")):
            self.cursed_berries[key] = CURSED_BERRY_WARNING
            # hehe: even cursed berries enjoy skating.
            if self.biome == 2:
                self.slide_ice_berry(position, movement_time)
            return
        warning = self.cursed_berries[key]
        if warning > 0:
            self.cursed_berries[key] = max(0, warning - elapsed)
            if warning == CURSED_BERRY_WARNING:
                self.audio.play("curse_awake", self.saved)
                self.queue_hazard_alert("Curse alert", "A cursed berry is waking up!", "#d5a5ef")
            if self.biome == 2:
                self.slide_ice_berry(position, movement_time)
            return
        if distance:
            speed = min(CURSED_BERRY_MAX_SPEED, CURSED_BERRY_SPEED +
                        (self.level - 1) * .35 + self.saved["difficulty"] * 8)
            candidate = position + delta * (min(distance, speed * movement_time * (.5 if self.skill_slow else 1)) / distance)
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
            if self.pickle_mode == "everything":
                draw_pickle(overlay, (x,y), "#5a773d", .24)
                continue
            color = (53, 43, 35, int(105 * (1 - age / 2.2)))
            pygame.draw.ellipse(overlay, color, (x - 5, y - 2, 10, 7))
            for offset in (-4, 0, 4):
                pygame.draw.circle(overlay, color, (x + offset, y - 5), 2)
        for fox in self.foxes:
            self.draw_fox_trail(overlay, fox)
        self.screen.blit(overlay, (0, 0))

    def draw_fox_trail(self, overlay, fox):
        # hehe: dill fingerprints.
        for point, age, angle in fox["fox_trail"]:
            if self.pickle_mode == "everything":
                draw_pickle(overlay, point, "#749945", .19, angle=math.degrees(angle))
                continue
            alpha = int(150 * (1 - age / FOX_TRAIL_LIFETIME))
            color = (112, 69, 40, alpha)
            direction = pygame.Vector2(math.cos(angle), math.sin(angle))
            side = pygame.Vector2(-direction.y, direction.x)
            scale = FOX_VARIANTS[fox["variant"]][0]
            pygame.draw.circle(overlay, color, tuple(map(int, point)), max(1, round(4*scale)))
            for offset in (-3, 0, 3):
                toe = point + direction * 5 * scale + side * offset * scale
                pygame.draw.circle(overlay, color, tuple(map(int, toe)), max(1, round(2*scale)))

    def draw_particles(self):
        overlay = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        overlay.set_clip(self.field)
        for point, velocity, color, age in self.particles:
            if self.pickle_mode == "everything":
                draw_pickle(overlay, point, color, max(.08,.22*(1-age/.55)))
                continue
            shade = pygame.Color(color)
            shade.a = int(255 * (1 - age / .55))
            pygame.draw.circle(overlay, shade, tuple(map(int, point)), max(1, int(5 * (1 - age / .55))))
        self.screen.blit(overlay, (0, 0))

    def damage(self):
        if self.dev_god or self.mode in ("relaxation", "speed") or self.invulnerable > 0 or self.magic_effects.get("Shield", 0) > 0:
            return
        self.invulnerable = DAMAGE_INVINCIBILITY + (.5 if self.saved["equipped_accessory"] == "Shield Pendant" else 0) + .3 * self.upgrade_rank("Protective Fur")
        if self.guardian:
            self.guardian = False
            return
        self.hearts -= 1
        if self.hearts <= 0 and self.has_skill("Second Chance") and not self.skill_second_chance:
            self.skill_second_chance = True
            self.hearts = 1
        if self.hearts == 1 and self.has_skill("Unbreakable") and not self.skill_emergency:
            self.skill_emergency = True
            self.magic_effects["Shield"] = max(5.0, self.magic_effects["Shield"])
            self.magic_capacity["Shield"] = self.magic_effects["Shield"]
        if self.hearts <= 0:
            self.finish(False)

    def update_hazards(self, elapsed, movement_time):
        # Warning circles give time to leave before a strike.
        if self.biome in (6, 7, 8, 9, 10, 13, 16, 18, 19):
            self.hazard_timer -= elapsed
            if self.hazard is None and self.hazard_timer <= 0:
                self.hazard = (self.position.copy(), 1.3)
                self.queue_hazard_alert("Hazard alert", "Move away from the yellow warning circle!", "#ff8778", priority=True)
            if self.hazard is not None:
                center, warning = self.hazard
                warning -= elapsed
                if warning <= 0:
                    if self.position.distance_to(center) < 65:
                        self.damage()
                    self.hazard = None
                    self.hazard_timer = (max(.8, 4 - self.mode_elapsed / 65)
                                         if self.mode == "survival" else max(1.8, 5 - self.biome * .25))
                else:
                    self.hazard = (center, warning)
        # The sneaky fox competes for berries in the jungle and final region.
        if self.fox_active() and self.state == "play":
            for fox in self.foxes:
                self.load_fox(fox)
                self.update_fox(elapsed, movement_time)
                self.store_fox(fox)

    def prepare_foxes(self):
        # hehe: a tiny criminal may be hiding in the woods.
        if self.mode not in ("adventure", "endless", "secret") or self.level < 51:
            return
        level, difficulty = self.level, self.saved["difficulty"]
        tier = sum(level >= threshold for threshold in (81,101,131,161,191))
        if self.biome in (5,9,14,19) or random.random() < .45:
            for _ in range(random.randint(1, FOX_LIMITS[tier][difficulty])):
                variants = ["Sneaky Fox"]
                if level >= 101: variants.append("Swift Fox")
                if level >= 151: variants.append("Shadow Fox")
                self.add_fox(random.choice(variants))
        if level >= 81 and random.random() < FOX_BANDIT_CHANCES[difficulty]:
            self.add_fox("Tiny Bandit Fox")

    def add_fox(self, variant):
        if variant == "Tiny Bandit Fox" and any(f["variant"] == variant for f in self.foxes):
            return
        for _ in range(200):
            point = pygame.Vector2(random.randint(self.field.left+45,self.field.right-45),
                                  random.randint(self.field.top+40,self.field.bottom-35))
            if (point.distance_to(self.position) > 100 and
                all(point.distance_to(f["competitor"]) > 48 for f in self.foxes) and
                not any(r.inflate(44,44).collidepoint(point) for r in self.obstacles)):
                break
        else:
            return
        self.foxes.append(dict(variant=variant, competitor=point, fox_facing=1,
            fox_walk=0, fox_escape=0, fox_stolen=None, fox_escape_target=point.copy(),
            fox_trail=[], fox_trail_timer=0.0, fox_paw_side=1))

    def load_fox(self, fox):
        self.current_fox = fox
        for key, value in fox.items():
            setattr(self, key, value)

    def store_fox(self, fox):
        for key in fox:
            fox[key] = getattr(self, key)

    def fox_radius(self):
        return FOX_COLLISION_RADIUS * FOX_VARIANTS[self.variant][0]

    def fox_other_clear(self, point):
        return all(f is self.current_fox or point.distance_to(f["competitor"]) >=
                   self.fox_radius() + FOX_COLLISION_RADIUS * FOX_VARIANTS[f["variant"]][0]
                   for f in self.foxes)

    def fox_active(self):
        return bool(self.foxes) and self.mode != "relaxation"

    def fox_bounds(self, point):
        scale = FOX_VARIANTS[self.variant][0]
        xpad, top, bottom = math.ceil(42*scale), math.ceil(38*scale), math.ceil(30*scale)
        return pygame.Vector2(max(self.field.left + xpad, min(self.field.right - xpad, point.x)),
                              max(self.field.top + top, min(self.field.bottom - bottom, point.y)))

    def fox_clear_path(self, start, end):
        # Expanded obstacles account for the fox's body, not just its center.
        diameter = math.ceil(2 * self.fox_radius())
        return not any(rect.inflate(diameter, diameter)
                       .clipline((round(start.x), round(start.y)), (round(end.x), round(end.y)))
                       for rect in self.obstacles)

    def fox_route(self, target):
        """Shortest visible route around solid obstacle corners."""
        start = self.competitor
        target = self.fox_bounds(target)
        if self.fox_clear_path(start, target):
            return target
        nodes = [start, target]
        for rect in self.obstacles:
            r = rect.inflate(math.ceil(2*self.fox_radius()) + 6, math.ceil(2*self.fox_radius()) + 6)
            for xy in (r.topleft, r.topright, r.bottomleft, r.bottomright):
                point = pygame.Vector2(xy)
                if self.fox_bounds(point) == point and self.fox_clear_path(point, point):
                    nodes.append(point)
        distance = {0: 0.0}
        previous = {}
        remaining = set(range(len(nodes)))
        while remaining:
            i = min(remaining, key=lambda k: distance.get(k, math.inf))
            if i not in distance:
                break
            remaining.remove(i)
            if i == 1:
                while previous[i] != 0:
                    i = previous[i]
                return nodes[i]
            for j in remaining:
                cost = distance[i] + nodes[i].distance_to(nodes[j])
                if cost < distance.get(j, math.inf) and self.fox_clear_path(nodes[i], nodes[j]):
                    distance[j] = cost
                    previous[j] = i
        return None

    def resolve_fox_contact(self, old_position):
        """Sweep the bear's movement against the fox to prevent tunneling."""
        radius = self.fox_radius() + FOX_BEAR_RADIUS
        delta = self.position - old_position
        steps = max(1, math.ceil(delta.length() / 5))
        last = old_position.copy()
        for i in range(1, steps + 1):
            point = old_position + delta * (i / steps)
            separation = point - self.competitor
            if separation.length() < radius:
                # Allow an already overlapping bear to move away.
                if separation.length() > last.distance_to(self.competitor) and last.distance_to(self.competitor) < radius:
                    last = point
                    continue
                self.position = last
                self.velocity.update(0, 0)
                if self.fox_bump_cooldown <= 0 and not self.dev_god:
                    away = last - self.competitor
                    if not away.length():
                        away = pygame.Vector2(1, 0)
                    away = away.normalize()
                    self.fox_knockback = away * FOX_KNOCKBACK_FORCE * FOX_VARIANTS[self.variant][0] * (.75 if self.saved["selected_bear"] == "Sloth Bear" else 1) * (1 - .1 * self.upgrade_rank("Heavy Paws")) * (.75 if self.has_skill("Gentle Landing") else 1) * (0 if self.has_skill("Lucky Escape") and random.random() < .20 else 1)
                    self.fox_knockback_time = FOX_KNOCKBACK_DURATION
                    self.fox_bump_cooldown = FOX_COLLISION_COOLDOWN
                    if not self.magic_effects["Frozen"] and not self.dev_freeze:
                        pushed = self.fox_bounds(self.competitor - away * 12)
                        if self.fox_clear_path(self.competitor, pushed) and self.fox_other_clear(pushed):
                            self.competitor = pushed
                return
            last = point

    def update_fox(self, elapsed, movement_time):
        """Seek reachable berries, steal them, and run away without phasing."""
        old = self.competitor.copy()
        movement_time *= .5 if self.skill_slow else 1
        if (self.has_skill("Pickpocket") and self.fox_escape > 0 and self.fox_stolen is not None
                and self.competitor.distance_to(self.position) < 65):
            if len(self.berries) < self.berry_limit:
                point = self.position.copy()
                self.berries.append((point, *self.fox_stolen))
                self.berry_age[id(point)] = 0
                self.fox_stolen = None
        if (self.variant == "Tiny Bandit Fox" and self.has_skill("Master Bandit")
                and not self.skill_bandit and self.competitor.distance_to(self.position) < 120):
            self.skill_bandit = True
            self.round_coins += 100
        waypoint = None
        if self.magic_effects["Repellent"]:
            away = self.competitor - self.position
            if not away.length(): away = pygame.Vector2(1,0)
            waypoint = self.fox_route(self.fox_bounds(self.competitor + away.normalize()*180))
            speed = FOX_ESCAPE_SPEED
        elif self.fox_escape > 0:
            self.fox_escape = max(0, self.fox_escape - elapsed)
            waypoint = self.fox_route(self.fox_escape_target)
            speed = FOX_ESCAPE_SPEED
            if self.fox_escape == 0:
                self.fox_stolen = None
        else:
            speed = FOX_SPEED
            fresh = sorted((berry for berry in self.berries if berry[1] != SPOILED_BERRY),
                           key=lambda item: self.competitor.distance_to(item[0]) / (berry_value(item[1],item[2]) ** .7 if self.variant in ("Shadow Fox", "Tiny Bandit Fox") else 1))
            for berry in fresh:
                if self.has_skill("Sneaky Paws") and self.position.distance_to(berry[0]) < 80:
                    continue
                steal_range = 18 + berry_radius(berry[2]) - berry_radius(1)
                if self.competitor.distance_to(berry[0]) < steal_range and self.fox_clear_path(self.competitor, berry[0]):
                    self.berries.remove(berry)
                    self.berry_age.pop(id(berry[0]), None)
                    self.ice_directions.pop(id(berry[0]), None)
                    self.fox_stolen = (berry[1], berry[2])
                    self.fox_escape = FOX_ESCAPE_TIME
                    self.audio.play("fox_steal", self.saved)
                    away = self.competitor - self.position
                    if not away.length():
                        away = pygame.Vector2(self.fox_facing, 0)
                    self.fox_escape_target = self.fox_bounds(self.competitor + away.normalize() * 130)
                    return
                # A berry near an edge is reachable only if within stealing range.
                if self.fox_bounds(berry[0]).distance_to(berry[0]) >= steal_range:
                    continue
                waypoint = self.fox_route(berry[0])
                if waypoint is not None and waypoint.distance_to(self.competitor) > .1:
                    break
                waypoint = None
        if waypoint is None:
            self.fox_walk = 0
            return
        delta = waypoint - self.competitor
        if delta.length():
            candidate = self.fox_bounds(self.competitor + delta.normalize() * min(delta.length(), speed * FOX_VARIANTS[self.variant][1] * movement_time))
            # Sweep the fox against the bear as well as the solid obstacles.
            travel = candidate - self.competitor
            steps = max(1, math.ceil(travel.length() / 5))
            for i in range(1, steps + 1):
                point = old + travel * (i / steps)
                if not self.fox_clear_path(self.competitor, point) or not self.fox_other_clear(point):
                    break
                if point.distance_to(self.position) < self.fox_radius() + FOX_BEAR_RADIUS:
                    if point.distance_to(self.position) <= self.competitor.distance_to(self.position):
                        if self.fox_bump_cooldown <= 0 and not self.dev_god:
                            away = self.position - self.competitor
                            if not away.length():
                                away = pygame.Vector2(1, 0)
                            self.fox_knockback = away.normalize() * FOX_KNOCKBACK_FORCE * FOX_VARIANTS[self.variant][0] * (.75 if self.saved["selected_bear"] == "Sloth Bear" else 1) * (1 - .1 * self.upgrade_rank("Heavy Paws")) * (.75 if self.has_skill("Gentle Landing") else 1) * (0 if self.has_skill("Lucky Escape") and random.random() < .20 else 1)
                            self.fox_knockback_time = FOX_KNOCKBACK_DURATION
                            self.fox_bump_cooldown = FOX_COLLISION_COOLDOWN
                        break
                self.competitor = point
        moved = self.competitor - old
        if moved.length() > .1:
            if abs(moved.x) > .1:
                self.fox_facing = 1 if moved.x > 0 else -1
            self.fox_walk += moved.length() * .15
            self.fox_trail_timer += elapsed
            interval = FOX_TRAIL_INTERVAL * (.65 if self.fox_escape else 1)
            if self.fox_trail_timer >= interval:
                self.fox_trail_timer %= interval
                direction = moved.normalize()
                side = pygame.Vector2(-direction.y, direction.x)
                point = old - direction * 12 + side * 6 * self.fox_paw_side
                self.fox_trail.append((point, 0, math.atan2(direction.y, direction.x)))
                self.fox_trail = self.fox_trail[-FOX_TRAIL_MAX:]
                self.fox_paw_side *= -1
                if self.fox_escape and self.saved.get("graphics_quality", "High") != "Low":
                    self.particles.append((old.copy(), -direction * 25, "#c8ab82", 0))
        else:
            self.fox_walk = 0

    def begin_mode(self, mode):
        """All three bonus modes are available from the beginning."""
        if mode not in ("relaxation", "speed", "survival"):
            return
        # Relaxation and Speed Run use the meadow; Survival uses storm hazards.
        self.start_level(70 if mode == "survival" else 1, mode=mode)

    def begin_endless(self):
        if not all(n in self.saved["completed_levels"] for n in range(1, 101)):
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
        region = REGION_BIOMES[region]
        if self.secret_id is not None:
            ground, trees = SECRET_TRAILS[self.secret_id][-2:]
        if self.pickle_mode == "everything":
            ground, trees = "#b4cb78", "#52723a"
        self.scene.fill(UI_COLORS["Background"])
        pygame.draw.rect(self.scene, ground, self.field, border_radius=24)
        for x, y in self.decorations:
            x = self.field.left + (x - FIELD.left) * self.field.width // FIELD.width
            y = self.field.top + (y - FIELD.top) * self.field.height // FIELD.height
            if self.secret_id is not None and (x+y) % 5 == 0:
                pygame.draw.polygon(self.scene, GOLD, [(x,y-4),(x+3,y),(x,y+4),(x-3,y)],1)
            if self.pickle_mode == "everything":
                if x % 3 == 0:
                    draw_pickle(self.scene, (x,y), "#9dbd67", .25, angle=(x+y)%80-40)
            elif region < 2:
                pygame.draw.line(self.scene, trees, (x, y + 4), (x + 2, y - 2), 2)
                if x % 3 == 0:
                    pygame.draw.circle(self.scene, GOLD, (x + 2, y - 3), 3)
            elif region == 2:
                pygame.draw.ellipse(self.scene, SCENERY_COLORS["Snow Patch"], (x - 7, y, 15, 5))
            elif region in (3, 13):
                pygame.draw.line(self.scene, CREAM, (x, y), (x, y + 5), 2)
                pygame.draw.ellipse(self.scene, SCENERY_COLORS["Mushroom"], (x - 5, y - 3, 11, 6))
            elif region == 10:
                pygame.draw.polygon(self.scene, trees, [(x-6,y+4),(x,y-6),(x+6,y+4)],1)
            elif region in (12,17):
                pygame.draw.circle(self.scene, "#ffe3ef", (x,y), 4)
            elif region == 15:
                pygame.draw.ellipse(self.scene, "#f0f7fb", (x-9,y-3,18,7))
            else:
                pygame.draw.circle(self.scene, SCENERY_COLORS["Ground Sparkle"], (x, y), 2)
        for index, y in enumerate(range(self.field.top + 66, self.field.bottom - 22, 100)):
            for x in (self.field.left + 29 + index % 2 * 9, self.field.right - 31 - index % 2 * 9):
                if self.pickle_mode == "everything":
                    draw_pickle(self.scene, (x,y-7), trees, 1.15)
                    continue
                pygame.draw.rect(self.scene, SCENERY_COLORS["Tree Trunk"], (x - 3, y, 7, 15))
                for offset in (10, 0, -10):
                    top = y - 27 + offset
                    pygame.draw.polygon(self.scene, trees, [(x, top), (x - 18, top + 23),
                                                           (x + 18, top + 23)])

    def draw_weather(self):
        time = self.animation_time
        region = biome_for(self.level) if self.dev_weather is None else self.dev_weather
        if region == 4:
            for band in range(3):
                points = [(x, 150 + band * 9 + 13 * math.sin(x / 110 + time * 0.6 + band))
                          for x in range(29, 778, 11)]
                pygame.draw.lines(self.screen, SCENERY_COLORS["Aurora"][band], False, points, 3)
            flight = (time % 5.5) / 0.65
            if flight < 1:
                x, y = 190 + flight * 400, 153 + flight * 115
                pygame.draw.line(self.screen, CREAM, (x - 42, y - 13), (x, y), 2)
        weather_count = {"Low": 16, "Medium": 32, "High": 64}[self.saved["graphics_quality"]]
        if self.pickle_mode == "everything":
            weather_count = min(16, weather_count)  # Keep collectible pickles distinct.
        for index, (seed_x, seed_y, phase) in enumerate(self.weather[:weather_count]):
            x = self.field.left + 12 + (seed_x * (self.field.width - 24) + 14 * math.sin(time + phase * 7)) % (self.field.width - 24)
            y = self.field.top + 10 + (seed_y * (self.field.height - 20) + time * (17 + phase * 19)) % (self.field.height - 20)
            rain = (region == 0 and (self.level in (2, 4) or int(time / 8) % 3 == 2))
            rain = rain or (region == 1 and index < 24 and int(time / 6) % 2 == 1)
            if region == 6:
                rain = True
            if self.dev_weather == 0:
                rain = False
            if self.pickle_mode in ("rain", "everything") and self.dev_weather != 0:
                y = FIELD.top + 12 + (seed_y * 480 + time * (125 + phase*70)) % 480
                draw_pickle(self.screen, (x,y), "#a6c767", .38 + phase*.15, angle=35*math.sin(time+phase*7))
            elif rain:
                y = self.field.top + 10 + (seed_y * (self.field.height - 30) + time * 250) % (self.field.height - 30)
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
        if self.phone_active and self.mobile_page() != "play" and str(value).strip():
            self.phone_rows.append(("text", str(value), size))
        # Cache additional font sizes on demand (including shop card headings).
        if size not in self.fonts:
            self.fonts[size] = pygame.font.Font(None, size)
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
        if self.phone_active and self.mobile_page() != "play":
            self.phone_rows.append(("button", phone_label or label, len(self.buttons) if action else -1))
            if action:
                self.buttons.append((rect, action))
            return
        self.text(label, rect.centerx, rect.centery - size // 3, size,
                  CREAM if action else UI_COLORS["Disabled Text"], center=True)
        if action:
            self.buttons.append((rect, action))

    def header(self, title, subtitle):
        if self.phone_active:
            self.phone_heading, self.phone_subtitle = title, subtitle
            return
        self.forecast_text(title, 400, 30, 740, 42, center=True)
        self.forecast_text(subtitle, 400, 79, 740, 24, GOLD, center=True)

    def draw_menu(self):
        """Keep the main menu focused on six primary actions."""
        if self.owner_can_test():
            self.button("Developer console", (22, 84, 158, 42), self.toggle_dev, 20)
        self.phone_heading = GAME_TITLE
        self.text(GAME_TITLE, 400, 35, 58, center=True)
        self.button("Player Profiles", (25, 28, 150, 39), lambda: self.show("players"), 20)
        self.button("? How to Play", (625, 28, 150, 39), self.open_help, 20)
        self.text("A cozy woodland adventure", 400, 91, 24, GOLD, center=True)
        draw_bear(self.screen, (400, 174), self.saved["equipped_accessory"], self.saved["selected_bear"])
        self.button("PLAY", (240, 230, 320, 60), lambda: self.show("modes"), 42)
        for index, (label, screen) in enumerate((
            ("World Atlas", "map"), ("Berry Shop", "shop"),
            ("My Adventure", "adventure"), ("Settings", "settings"),
        )):
            self.button(label, (240, 302 + index * 53, 320, 45),
                        self.open_atlas if screen == "map" else lambda screen=screen: self.show(screen), 30)
        self.button("Exit Game", (240, 514, 320, 45), self.exit_game, 30)
        self.text(f"Playing as {self.player_name} | {self.saved['coins']:,} Berry Coins", 400, 583, 24, GOLD, center=True)

    def exit_game(self):
        self.save()
        self.running = False

    def draw_modes(self):
        self.header("Play", "Choose your adventure")
        unlocked = all(n in self.saved["completed_levels"] for n in range(1, 101))
        modes = [
            ("Adventure Mode", f"Continue the {len(LEVELS):,}-level campaign", self.resume_adventure),
            ("Endless Mode", f"Best: {self.saved['endless_best']:,}" if unlocked else "Clear the original 100 levels to unlock", self.begin_endless if unlocked else None),
            ("Relaxation Mode", "No timer or hazards. Enjoy the meadow.", lambda: self.begin_mode("relaxation")),
            ("Speed Run", f"30 seconds | Best: {self.saved['speed_best']:,}", lambda: self.begin_mode("speed")),
            ("Survival Mode", f"Survive the storm | Best: {self.saved['survival_seconds']:.2f}s", lambda: self.begin_mode("survival")),
        ]
        for i, (name, detail, action) in enumerate(modes):
            y = 124 + i * 80
            self.button(name, (120, y, 560, 43), action, 30)
            self.text(detail, 400, y + 48, 20, GOLD, center=True)
        self.button("Back", (300, 550, 200, 46), lambda: self.show("menu"))

    def has_skill(self, name):
        # Keep the fixed-time score competition unchanged.
        return self.mode != "speed" and name in self.saved.get("skills", [])

    def skill_available(self):
        return max(0, skill_budget(self.saved) - len(self.saved["skills"]))

    def skill_can_unlock(self, branch, index):
        name = SKILL_TREES[branch][index][0]
        previous = skill_prerequisite(branch, index)
        owned = self.saved["skills"]
        return (self.skill_available() > 0 and name not in owned and
                name not in PENDING_SKILLS and (previous is None or previous in owned))

    def skill_can_spend(self):
        return any(self.skill_can_unlock(branch, i)
                   for branch, rows in SKILL_TREES.items() for i in range(len(rows)))

    def first_spendable_branch(self):
        return next((branch for branch, rows in SKILL_TREES.items()
                     if any(self.skill_can_unlock(branch,i) for i in range(len(rows)))), "Forager")

    def is_chapter_end(self, level):
        return level in REGION_ENDS and level == atlas_chapter_bounds(region_for(level)//ATLAS_REGIONS_PER_CHAPTER)[1]

    def buy_skill(self, branch, index):
        if self.skill_can_unlock(branch,index):
            self.saved["skills"].append(SKILL_TREES[branch][index][0])
            self.save()
            self.buttons.clear()

    def select_skill_branch(self, branch):
        self.skill_branch = branch
        self.buttons.clear()

    def request_skill_reset(self):
        if self.saved["skills"]:
            self.skill_reset_pending = True
            self.buttons.clear()

    def cancel_skill_reset(self):
        self.skill_reset_pending = False
        self.buttons.clear()

    def reset_skills(self):
        self.saved["skills"] = []
        self.save()
        # Stay inside the shop even during a mandatory region or chapter visit.
        self.cancel_skill_reset()

    def draw_skill_reset(self):
        self.phone_rows.clear()
        self.phone_heading = "Reset skill trees"
        self.phone_subtitle = ""
        self.buttons.clear()
        shade = pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA)
        shade.fill((0,0,0,170))
        self.screen.blit(shade,(0,0))
        pygame.draw.rect(self.screen,UI_COLORS["Panel"],(140,190,520,255),border_radius=15)
        pygame.draw.rect(self.screen,GOLD,(140,190,520,255),2,border_radius=15)
        self.text("Reset all skill trees?",400,215,36,GOLD,True)
        self.text(f"{len(self.saved['skills'])} spent skill point{'s' if len(self.saved['skills']) != 1 else ''} will be returned.",400,267,24,CREAM,True)
        self.text("Your coins, bears and level progress will stay the same.",400,304,21,CREAM,True)
        self.button("Cancel",(165,365,220,48),self.cancel_skill_reset,25)
        self.button("Reset skills",(415,365,220,48),self.reset_skills,25)

    def draw_skill_shop(self):
        """Four skill branches in the Berry Shop, with a roomy list of five abilities."""
        owned = self.saved["skills"]
        budget = skill_budget(self.saved)
        available = self.skill_available()
        for i,(branch,rows) in enumerate(SKILL_TREES.items()):
            x=40+i*182
            active_rows=[name for name,_ in rows if name not in PENDING_SKILLS]
            learned=sum(name in owned for name in active_rows)
            self.button(f"{branch}  {learned}/{len(active_rows)}",(x,164,174,36),
                        lambda b=branch:self.select_skill_branch(b),22)
            if branch==self.skill_branch:
                pygame.draw.rect(self.screen,SKILL_COLORS[i],(x,164,174,36),2,border_radius=8)
        branch=self.skill_branch
        color=SKILL_COLORS[list(SKILL_TREES).index(branch)]
        for index,(name,description) in enumerate(SKILL_TREES[branch]):
            y=207+index*64
            previous=skill_prerequisite(branch,index)
            eligible=self.skill_can_unlock(branch,index)
            pygame.draw.rect(self.screen,UI_COLORS["Panel"],(40,y,720,58),border_radius=9)
            if name in owned:
                pygame.draw.rect(self.screen,color,(40,y,720,58),1,border_radius=9)
            self.forecast_text(name,55,y+5,470,25,color)
            self.forecast_text(description,55,y+31,490,22)
            if eligible:
                self.button("Unlock - 1 point",(555,y+10,190,38),lambda b=branch,i=index:self.buy_skill(b,i),22)
            else:
                status=("Learned" if name in owned else "Coming soon" if name in PENDING_SKILLS else
                        f"Requires {previous}" if previous and previous not in owned else "Need 1 skill point")
                self.forecast_text(status,650,y+20,185,22,color if name in owned else "#b6c3b7",True)
        summary=f"{budget} earned / {len(owned)} spent  |  1 point per regional finale"
        if available and not self.skill_can_spend():
            summary=f"{available} unspent  |  All available skills learned"
        self.forecast_text(summary,40,535,550,21,GOLD)
        self.button("Reset skills",(610,527,150,32),self.request_skill_reset if owned else None,20)

    def draw_adventure(self):
        self.header("My Adventure", f"Playing as {self.player_name}")
        entries=[("Leaderboard","leaderboard"),("Achievements","achievements"),("Statistics","statistics")]
        if self.saved["secret_discovered"]:
            entries.append(("Hidden Trail Journal","secret_journal"))
        for index,(label,screen) in enumerate(entries):
            self.button(label,(210,145+index*85,380,62),lambda screen=screen:self.show(screen),30)
        self.button("Global Scoreboard", (210, 467, 380, 60), self.open_global_scores, 30)
        self.button("Back", (300, 550, 200, 46), lambda: self.show("menu"))

    def draw_secret_journal(self):
        self.header("Hidden Trail Journal", f"{len(self.saved['secret_completed'])} completed  |  Only discovered trails appear")
        for i, anchor in enumerate(self.saved["secret_discovered"]):
            bear, title, _, _, _, _, _, reward, _, _ = SECRET_TRAILS[anchor]
            y = 115 + i*52
            cleared = anchor in self.saved["secret_completed"]
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (35,y,730,48), border_radius=8)
            self.forecast_text(title, 48,y+4,490,25,GOLD if cleared else CREAM)
            self.forecast_text(f"Level {anchor} | {bear} | " + ("Cleared" if cleared else f"Reward: {reward:,} coins"),48,y+26,490,19)
            self.button("Explore" if self.secret_eligible(anchor) else "Select required bear", (555,y+6,195,36),
                        (lambda a=anchor:self.start_secret(a)) if self.secret_eligible(anchor) else None, 20)
        self.button("Back", (300,565,200,45), lambda:self.show("adventure"))


    def open_global_scores(self):
        board = getattr(window, "berryScores", None)
        if board:
            catalog = {"regionEnds": list(REGION_ENDS), "regions": [row[0] for row in REGIONS], "levels": [row[0] for row in LEVELS],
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
                 ("Achievements", f"{len(self.saved['achievements'])} / {len(REGIONS)+1}")]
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
        self.touch_target = None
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
        self.dev_bundle_size = 1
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
        self.dev_level = max(1,min(len(LEVELS),self.dev_level+amount))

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

    def dev_spawn(self, kind, count=1):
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
        elif kind == "fox" or kind in FOX_VARIANTS:
            self.add_fox("Sneaky Fox" if kind == "fox" else kind)
        else:
            index = SPOILED_BERRY if kind == "curse" else kind
            self.berries.append((point,index,1 if index == SPOILED_BERRY else count))
            self.berry_age[id(point)] = 0
            if self.biome == 2:
                self.ice_directions[id(point)] = random.choice((-1, 1))
            if kind == "curse":
                self.cursed_berries[id(point)] = CURSED_BERRY_WARNING

    def dev_clear(self):
        self.berries.clear()
        self.berry_age.clear()
        self.ice_directions.clear()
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

    def dev_secret(self, anchor):
        if self.dev_backup is None or anchor not in SECRET_TRAILS:
            return
        bear = SECRET_TRAILS[anchor][0]
        if bear not in self.saved["owned_bears"]:
            self.saved["owned_bears"].append(bear)
        self.saved["selected_bear"] = bear
        if anchor not in self.saved["completed_levels"]:
            self.saved["completed_levels"].append(anchor)
        self.saved["unlocked_level"] = max(self.saved["unlocked_level"],anchor)
        self.saved["pending_shop"] = 0
        self.saved["regional_result"] = None
        self.start_secret(anchor)
        self.dev_open = False

    def draw_dev(self):
        # hehe: definitely not a secret chaos machine.
        self.buttons.clear()
        self.screen.fill("#171b24")
        self.header("Developer Console", "Temporary test profile - changes never saved")
        for i, tab in enumerate(("Player","Levels","Spawn","Debug","Secrets")):
            self.button(tab,(25+i*151,105,145,36),lambda t=tab:setattr(self,"dev_tab",t))
        play = self.state == "play"
        def buttons(items):
            for i,(label,action) in enumerate(items):
                self.button(label,(35+(i%2)*370,170+(i//2)*(30 if self.dev_tab == "Spawn" else 46),350,28 if self.dev_tab == "Spawn" else 40),action,24)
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
                     ("Max upgrades (next round)",lambda:self.saved.update(upgrades=[row[0] for row in UPGRADES+MAGIC_UPGRADES]))])
        elif self.dev_tab == "Levels":
            self.text(f"Selected level: {self.dev_level:,} / {len(LEVELS):,}",400,145,24,GOLD,center=True)
            buttons([("-1",lambda:self.dev_change_level(-1)),("+1",lambda:self.dev_change_level(1)),
                     ("-10",lambda:self.dev_change_level(-10)),("+10",lambda:self.dev_change_level(10)),
                     ("-100",lambda:self.dev_change_level(-100)),("+100",lambda:self.dev_change_level(100)),
                     ("Load selected level",self.dev_load),("Unlock all levels",lambda:self.saved.update(unlocked_level=len(LEVELS))),
                     ("Instant win",self.dev_complete if play else None),("Complete finale objective",self.dev_finale if play else None),
                     ("Open test shop",self.dev_shop),
                     ("Level 9 - hehe",lambda:setattr(self,"dev_level",9)),
                     ("Level 91 - hehe",lambda:setattr(self,"dev_level",91)),
                     ("Level 910 - hehe",lambda:setattr(self,"dev_level",910))])
        elif self.dev_tab == "Secrets":
            self.text("hehe: test the hidden trails",400,145,24,GOLD,center=True)
            buttons([(f"{a}: {row[1]}",lambda a=a:self.dev_secret(a)) for a,row in SECRET_TRAILS.items()])
        elif self.dev_tab == "Spawn":
            for count in BUNDLE_COUNTS:
                self.button(f"Bundle x{count}" + (" *" if count==self.dev_bundle_size else ""),
                            (35+(count-1)*244,143,230,25),
                            lambda c=count:setattr(self,"dev_bundle_size",c),18)
            items = [(f"{row[0]} x{self.dev_bundle_size}" if i!=SPOILED_BERRY else row[0],
                      lambda k=i,c=self.dev_bundle_size:self.dev_spawn(k,c)) for i,row in enumerate(BERRIES)]
            items += [("Cursed berry",lambda:self.dev_spawn("curse"))]
            items += [(name, lambda k=name:self.dev_spawn(k)) for name in FOX_VARIANTS]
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
                self.text(f"Pickups: {len(self.berries)} | Fruits: {sum(c for _,_,c in self.berries)} | Cursed: {len(self.cursed_berries)}",400,390,24,center=True)
        self.button("Close console",(35,570,350,45),lambda:setattr(self,"dev_open",False))
        self.button("Exit test profile",(415,570,350,45),self.exit_dev)

    def toggle_hazard_alerts(self):
        self.saved["hazard_alerts"] = not self.saved.get("hazard_alerts", True)
        self.save()

    def draw_settings(self):
        self.header("Settings", "Make the adventure your own")
        difficulty = DIFFICULTIES[self.saved["difficulty"]][0]
        self.button("Audio", (190, 140, 420, 62), lambda: self.show("audio"), 30)
        self.button(f"Controls: {self.saved['controls']}", (190, 224, 420, 62), self.cycle_controls, 30)
        self.button(f"Difficulty: {difficulty}", (190, 308, 420, 62), self.cycle_difficulty, 30)
        self.button(f"Timer display: {self.saved['timer_display']}", (190, 392, 420, 62),
                    self.cycle_timer_display, 30)
        self.button("Display Settings", (190, 465, 420, 55), lambda: self.show("display"), 30)
        self.button("Hazard alerts: " + ("On" if self.saved.get("hazard_alerts", True) else "Off"), (190, 526, 420, 40), self.toggle_hazard_alerts, 24)
        self.button("Back", (300, 578, 200, 46), lambda: self.show("menu"))

    def open_help(self):
        self.help_tab = "Controls"
        self.show("help")

    def select_help_tab(self, tab):
        self.help_tab = tab
        self.magic_help_page = 0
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
                    ("Level goals", "Check the goal before starting; Space or Esc pauses during play."),
                    ("Regional finales", "Clear a finale for a skill point; spend it in the Berry Shop."),
                    ("Progress", "Explore chapters and regions in the World Atlas, or type a level number."),
                    ("Hidden trails", "Certain bears reveal secret paths on cleared levels. Hehe.")]
        elif self.help_tab == "Hazards":
            rows = [("Sneaky Fox", "Steals berries; bumping into it pushes you back without damage."),
                    ("Ice", "Bears slide on ice; berries move left and right."),
                    ("Lightning and timed hazards", "Move away from warning circles before they strike."),
                    ("Obstacles and lava", "Navigate blocked ground. Hits grant 2 seconds of protection."),
                    ("Darkness", "Visibility is reduced in certain regions."),
                    ("Spoiled berries", "Never expire; spawn caps and cooldowns limit their numbers."),
                    ("Cursed berries", "Purple spoiled berries warn, then chase. Frozen stops them.")]
        elif self.help_tab == "Berries":
            self.draw_berry_bundle_guide()
            self.button("Back to main menu", (280, 550, 240, 46), lambda: self.show("menu"))
            return
        else:
            rows = [(kind+" Berry", f"Level {level}: {description}")
                    for kind, (_, level, _, description) in MAGIC_BERRIES.items()]
        if self.phone_active and self.help_tab == "Controls":
            rows = [("Touch", "Tap or drag inside the meadow to guide your bear."),
                    ("Pause", "Tap Pause during a round.")] + rows[3:]
        offset = getattr(self,"magic_help_page",0)*6 if self.help_tab == "Magic" else 0
        if self.help_tab == "Magic":
            rows = rows[offset:offset+6]
            self.button("Prev", (40,550,130,42), lambda:setattr(self,"magic_help_page",0),20)
            self.button("Next", (630,550,130,42), lambda:setattr(self,"magic_help_page",1),20)
        for index, (name, description) in enumerate(rows):
            y = 166 + index*54 if self.help_tab in ("Hazards", "Controls") else 170 + index*60
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40,y,720,53), border_radius=9)
            x = 57
            if self.help_tab == "Magic":
                draw_magic_berry(self.screen, (70,y+26), list(MAGIC_BERRIES)[index+offset])
                x = 100
            self.text(name, x, y+5, 24, GOLD)
            self.text(description, x, y+28, 20)
        self.button("Back to main menu", (280, 550, 240, 46), lambda: self.show("menu"))

    def draw_berry_bundle_guide(self):
        """Show the exact base points and appearance of single/double/triple berries."""
        columns=(270,440,610)
        self.text("Berry type",55,166,22,GOLD)
        for i,x in enumerate(columns,1):
            self.text(f"{i} {'berry' if i==1 else 'berries'}",x+45,166,22,GOLD,True)
        for kind,(name,_,points,_) in enumerate(BERRIES[:-1]):
            y=188+kind*61
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40,y,720,56),border_radius=8)
            self.text(name,55,y+17,24)
            for count,x in enumerate(columns,1):
                draw_berry(self.screen,(x,y+29),kind,.88,count=count)
                self.text(f"+{berry_value(kind,count)}",x+31,y+17,24,GOLD)
        pygame.draw.rect(self.screen,UI_COLORS["Panel"],(40,496,720,45),border_radius=8)
        draw_berry(self.screen,(65,519),SPOILED_BERRY,.8)
        self.text("Spoiled: -50 points; no bundles. Magic effects and combos are extra.",90,509,22)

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
        pages = math.ceil(len(CHARACTERS) / 6)
        self.shop_page = min(self.shop_page, pages - 1)
        self.button("Previous", (40, 157, 150, 30), (lambda: self.select_shop_page(self.shop_page - 1)) if self.shop_page else None, 20)
        self.text(f"Page {self.shop_page+1}/{pages}", 400, 161, 20, center=True)
        self.button("Next", (610, 157, 150, 30), (lambda: self.select_shop_page(self.shop_page + 1)) if self.shop_page < pages-1 else None, 20)
        for index, row in enumerate(CHARACTERS[self.shop_page*6:self.shop_page*6+6]):
            name, cost, required, _, ability = row
            x = 30 + (index % 3) * 250
            y = 190 + (index // 3) * 170
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (x, y, 240, 166), border_radius=12)
            self.text(name, x + 120, y + 11, 24, GOLD, center=True)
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
            self.button(label, (x + 14, y + 124, 212, 34), action, 20)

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
            self.button("-", (55, y+35, 70, 44), lambda key=key: self.change_volume(key, -5), phone_label=f"Decrease {label.lower()}")
            self.button("+", (645, y+35, 70, 44), lambda key=key: self.change_volume(key, 5), phone_label=f"Increase {label.lower()}")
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
            self.button("Back", (610, 548, 150, 43), lambda: self.show("menu" if attribute == "player_page" else "adventure"))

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
            self.button("", rect, lambda name=name: self.switch_player(name), phone_label=label)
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

    # WORLD ATLAS NAVIGATION
    def next_adventure_level(self):
        completed = set(self.saved["completed_levels"])
        return next((n for n in range(1, self.saved["unlocked_level"]+1)
                     if n not in completed), self.saved["unlocked_level"])

    def reset_atlas(self):
        level = self.next_adventure_level()
        self.map_region = region_for(level)
        self.map_chapter = self.map_region // ATLAS_REGIONS_PER_CHAPTER
        self.map_chapter_page = self.map_chapter // ATLAS_CARDS_PER_PAGE
        self.map_level_page = 0
        self.map_view = "chapters"
        self.map_focus_level = None
        self.map_search_text = ""
        self.map_search_active = False
        self.map_search_error = ""

    def open_atlas(self):
        # Main menu always opens the overview, with the active chapter in view.
        self.reset_atlas()
        self.show("map")

    def atlas_clear_search(self):
        self.map_search_active = False
        self.map_search_text = ""
        self.map_search_error = ""

    def atlas_open_chapters(self):
        self.map_view = "chapters"
        self.map_chapter_page = self.map_chapter // ATLAS_CARDS_PER_PAGE
        self.atlas_clear_search()
        self.buttons.clear()

    def atlas_open_chapter(self, chapter):
        self.map_chapter = max(0, min(atlas_chapter_count()-1, chapter))
        self.map_chapter_page = self.map_chapter // ATLAS_CARDS_PER_PAGE
        self.map_view = "regions"
        self.map_focus_level = None
        self.atlas_clear_search()
        self.buttons.clear()

    def atlas_open_region(self, region):
        self.map_region = max(0, min(len(REGIONS)-1, region))
        self.map_chapter = self.map_region // ATLAS_REGIONS_PER_CHAPTER
        self.map_chapter_page = self.map_chapter // ATLAS_CARDS_PER_PAGE
        self.map_level_page = 0
        self.map_focus_level = None
        self.map_view = "levels"
        self.atlas_clear_search()
        self.buttons.clear()

    def atlas_go_to_level(self, level):
        if not 1 <= level <= len(LEVELS):
            return False
        self.atlas_open_region(region_for(level))
        start, _ = atlas_region_bounds(self.map_region)
        self.map_level_page = (level-start)//ATLAS_CARDS_PER_PAGE
        self.map_focus_level = level
        return True

    def map_to_progress(self):
        self.atlas_go_to_level(self.next_adventure_level())

    def atlas_back(self):
        if self.map_view == "levels":
            self.atlas_open_chapter(self.map_chapter)
        elif self.map_view == "regions":
            self.atlas_open_chapters()
        else:
            self.show("menu")

    def atlas_can_step(self, direction):
        if self.map_view == "chapters":
            return 0 <= self.map_chapter_page + direction < math.ceil(atlas_chapter_count()/ATLAS_CARDS_PER_PAGE)
        if self.map_view == "regions":
            return 0 <= self.map_chapter + direction < atlas_chapter_count()
        first, last = atlas_region_bounds(self.map_region)
        pages = math.ceil((last-first+1)/ATLAS_CARDS_PER_PAGE)
        return (0 <= self.map_level_page+direction < pages or
                0 <= self.map_region+direction < len(REGIONS))

    def atlas_step(self, direction):
        if not self.atlas_can_step(direction):
            return
        self.atlas_clear_search()
        if self.map_view == "chapters":
            self.map_chapter_page += direction
        elif self.map_view == "regions":
            self.atlas_open_chapter(self.map_chapter + direction)
        else:
            first, last = atlas_region_bounds(self.map_region)
            pages = math.ceil((last-first+1)/ATLAS_CARDS_PER_PAGE)
            if 0 <= self.map_level_page+direction < pages:
                self.map_level_page += direction
                self.map_focus_level = None
            else:
                self.atlas_open_region(self.map_region+direction)
                if direction < 0:
                    first, last = atlas_region_bounds(self.map_region)
                    self.map_level_page = (last-first)//ATLAS_CARDS_PER_PAGE
        self.buttons.clear()

    def atlas_focus_search(self):
        if not self.map_search_active:
            self.map_search_text = ""
        self.map_search_active = True
        self.map_search_error = ""

    def atlas_submit_search(self):
        value = self.map_search_text.strip()
        if not value.isascii() or not value.isdigit() or not self.atlas_go_to_level(int(value)):
            self.map_search_error = f"Enter a level from 1 to {len(LEVELS):,}."
            self.map_search_active = True

    def atlas_key(self, event):
        key = event.key
        if key == pygame.K_ESCAPE:
            if self.map_search_active:
                self.atlas_clear_search()
            else:
                self.atlas_back()
            return True
        if key == pygame.K_SLASH or (key == pygame.K_f and event.mod & pygame.KMOD_CTRL):
            self.atlas_focus_search()
            return True
        # Ordinary number keys and numeric keypad work without opening another popup.
        digit = getattr(event, "unicode", "")
        if not (len(digit)==1 and digit in "0123456789"):
            keypad = {getattr(pygame, f"K_KP{i}", -100-i):str(i) for i in range(10)}
            digit = keypad.get(key, "")
        if digit and not event.mod & (pygame.KMOD_CTRL | pygame.KMOD_ALT):
            if not self.map_search_active:
                self.atlas_focus_search()
            if len(self.map_search_text) < max(5,len(str(len(LEVELS)))+1):
                self.map_search_text += digit
            self.map_search_error = ""
            return True
        if self.map_search_active:
            if key == pygame.K_BACKSPACE:
                self.map_search_text = self.map_search_text[:-1]
                self.map_search_error = ""
            elif key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.atlas_submit_search()
            return True
        if key in (pygame.K_LEFT, pygame.K_PAGEUP):
            self.atlas_step(-1)
            return True
        if key in (pygame.K_RIGHT, pygame.K_PAGEDOWN):
            self.atlas_step(1)
            return True
        return False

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

    def atlas_card(self, rect, action, outline=None):
        mouse = self.mouse_on_picture(pygame.mouse.get_pos())
        fill = "#415a47" if action and rect.collidepoint(mouse) else UI_COLORS["Panel"]
        if action is None:
            fill = "#303a35"
        pygame.draw.rect(self.screen, fill, rect, border_radius=10)
        pygame.draw.rect(self.screen, outline or "#51675a", rect, 2 if outline else 1, border_radius=10)
        if action:
            self.buttons.append((rect, action))

    def atlas_thumbnail(self, x, y, region):
        """Small biome illustration using the same palette as the actual playfield."""
        _, ground, trees, _ = REGIONS[region]
        biome = REGION_BIOMES[region]
        tile = pygame.Surface((61,54))
        tile.fill(ground)
        if biome in (4,9,16,18,19):
            pygame.draw.circle(tile, "#f3dfad", (45,13), 9)
            pygame.draw.circle(tile, ground, (49,10), 8)
            for sx,sy in ((9,9),(25,6),(36,25),(52,28)):
                pygame.draw.circle(tile, CREAM, (sx,sy), 1)
        pygame.draw.ellipse(tile, trees, (-18,27,88,50))
        if biome in (2,7,8,10):
            for px,py,w in ((-4,10,42),(18,5,45)):
                pygame.draw.polygon(tile, trees, [(px,43),(px+w//2,py),(px+w,43)])
                if biome == 2:
                    pygame.draw.polygon(tile, "#edf5f7", [(px+w//2,py),(px+w//2-8,py+16),(px+w//2+8,py+16)])
        else:
            for tx,ty in ((11,15),(31,21),(51,12)):
                pygame.draw.rect(tile, "#72533b", (tx-2,ty+16,4,16))
                pygame.draw.polygon(tile, trees, [(tx,ty),(tx-11,ty+24),(tx+11,ty+24)])
        self.screen.blit(tile,(x,y))

    def atlas_progress_card(self, rect, index, chapter, completed, progress):
        if chapter:
            first,last = atlas_chapter_bounds(index)
            chapter_start = index*ATLAS_REGIONS_PER_CHAPTER
            chapter_end = min(len(REGIONS)-1, chapter_start+ATLAS_REGIONS_PER_CHAPTER-1)
            # Vary the atlas illustrations across chapters instead of repeating
            # the first forest/desert in every new expedition.
            region = min(chapter_end, chapter_start + index%ATLAS_REGIONS_PER_CHAPTER)
            name = atlas_chapter_name(index)
            action = lambda i=index:self.atlas_open_chapter(i)
            number = f"Chapter {index+1}"
        else:
            first,last = atlas_region_bounds(index)
            region = index
            name = REGIONS[index][0]
            action = lambda i=index:self.atlas_open_region(i)
            number = f"Region {index+1}"
        count = sum(n in completed for n in range(first,last+1))
        total = last-first+1
        current = first <= progress <= last and progress not in completed
        outline = GOLD if current else "#82b67d" if count==total else None
        if self.phone_active:
            self.button(f"{number}. {name}", rect, action)
            self.text(f"Levels {first:,} to {last:,}  |  {count}/{total} cleared", 0, 0)
            return
        self.atlas_card(rect,action,outline)
        x,y=rect.topleft
        self.atlas_thumbnail(x+9,y+10,region)
        self.forecast_text(name,x+80,y+6,rect.width-92,25)
        status = "Complete" if count==total else f"{count}/{total} | Next" if current else "Locked" if first>self.saved["unlocked_level"] else f"{count}/{total} cleared"
        self.forecast_text(f"{number}  |  Lv {first:,}-{last:,}",x+80,y+31,rect.width-92,19,"#c2d4c5")
        self.draw_hud_bar(x+80,y+58,rect.width-194,count/total,"#96d48a")
        self.forecast_text(status,x+rect.width-13-47,y+51,105,19,GOLD if current else "#96d48a" if count==total else CREAM,True)

    def atlas_level_card(self, rect, level, completed, progress):
        name, target, seconds = LEVELS[level-1]
        unlocked = level <= self.saved["unlocked_level"]
        done = level in completed
        current = level == progress and not done
        focused = self.map_focus_level == level
        finale = level in FINALES
        x,y=rect.topleft
        # Only the correct bear sees the portal. Its hit area takes priority over replay.
        trail = self.secret_eligible(level)
        outline = "#a7d9ed" if focused else GOLD if current else "#82b67d" if done else None
        if self.phone_active:
            self.button(f"{level}. {name}", rect, (lambda: self.start_level(level)) if unlocked else None)
            status = "Cleared" if done else "Available" if unlocked else "Locked"
            multiplier = DIFFICULTIES[self.saved["difficulty"]][2]
            self.text(f"{status} | {round(target * multiplier):,} points | Best {self.saved['best_scores'].get(str(level),0):,}", 0, 0)
            if trail and unlocked:
                self.button("Hidden trail", rect, lambda: self.start_secret(level))
            return
        self.atlas_card(rect,None,outline)
        if unlocked and rect.collidepoint(self.mouse_on_picture(pygame.mouse.get_pos())):
            pygame.draw.rect(self.screen,"#415a47",rect.inflate(-4,-4),border_radius=8)
        if unlocked:
            if trail:
                self.buttons.append((pygame.Rect(x+280,y+45,73,25),lambda n=level:self.start_secret(n)))
            self.buttons.append((rect,lambda n=level:self.start_level(n)))
        badge = pygame.Rect(x+8,y+8,48,37)
        badge_color = "#b38846" if finale and unlocked else "#719660" if done else "#506d57" if unlocked else "#414c43"
        pygame.draw.rect(self.screen,badge_color,badge,border_radius=7)
        self.forecast_text(str(level),badge.centerx,y+15,44,25,CREAM,True)
        title = ("Finale: " + FINALES[level][0]) if finale else name
        self.forecast_text(title,x+65,y+7,rect.width-75,24,GOLD if finale and unlocked else CREAM if unlocked else "#a5b2a7")
        _,tf,sf,_ = DIFFICULTIES[self.saved["difficulty"]]
        seconds = seconds*tf + 5*(self.saved["selected_bear"]=="Royal Bear") + 3*(self.saved["equipped_accessory"]=="Pocket Watch") + self.upgrade_rank("Time Keeper")
        detail = f"{round(target*sf):,} pts  |  {math.ceil(seconds)}s"
        self.forecast_text(detail,x+65,y+29,190,19,"#b9cdbf")
        status = "Cleared" if done else "Next" if current else "Play" if unlocked else "Locked"
        self.text(status,x+rect.width-44,y+30,19,"#96d48a" if done else GOLD if current else CREAM if unlocked else "#a5b2a7",True)
        if unlocked:
            self.forecast_text(f"Best {self.saved['best_scores'].get(str(level),0):,}",x+10,y+51,105,19)
            record = self.saved["best_times"].get(str(level))
            if record is not None:
                self.forecast_text(f"{record:.2f}s fastest",x+121,y+51,105,18)
            self.draw_stars(x+235 if trail else x+300,y+60,self.saved["stars"].get(str(level),0),6)
            if trail:
                # The clickable rectangle was registered before the level card above.
                pygame.draw.rect(self.screen,"#6c526d",(x+280,y+45,73,25),border_radius=6)
                self.text("Trail...",x+316,y+49,18,CREAM,True)
        elif finale:
            self.text("Regional finale",x+10,y+51,19,"#a5b2a7")

    def draw_atlas_search(self):
        if self.phone_active:
            self.phone_rows.append(("search", "Find a level", len(LEVELS)))
            return
        field = pygame.Rect(506,111,195,36)
        pygame.draw.rect(self.screen,"#1f3028",field,border_radius=7)
        pygame.draw.rect(self.screen,GOLD if self.map_search_active else "#65816c",field,2,border_radius=7)
        self.buttons.append((field,self.atlas_focus_search))
        value = self.map_search_text or f"Find level 1-{len(LEVELS):,}"
        self.forecast_text(value,field.x+9,field.y+8,field.width-18,22,CREAM if self.map_search_text else "#a8c0ad")
        if self.map_search_active and int(self.animation_time*2)%2==0:
            width=self.fonts[22].size(self.map_search_text)[0] if 22 in self.fonts else 0
            caret_x=min(field.right-8,field.x+10+width)
            pygame.draw.line(self.screen,GOLD,(caret_x,field.y+8),(caret_x,field.bottom-8),2)
        self.button("Go",(710,111,65,36),self.atlas_submit_search,22)

    def draw_map(self):
        """Hierarchical atlas: chapters -> regions -> playable level cards."""
        completed = set(self.saved["completed_levels"])
        progress = self.next_adventure_level()
        if self.map_view == "chapters":
            self.header("World Atlas",f"{len(LEVELS):,} levels  |  {len(REGIONS):,} regions  |  {len(completed):,} cleared")
            self.text("Choose a chapter",26,121,24,GOLD)
            first = self.map_chapter_page*ATLAS_CARDS_PER_PAGE
            entries = range(first,min(atlas_chapter_count(),first+ATLAS_CARDS_PER_PAGE))
        elif self.map_view == "regions":
            first_level,last_level = atlas_chapter_bounds(self.map_chapter)
            self.header(atlas_chapter_name(self.map_chapter),f"Chapter {self.map_chapter+1} of {atlas_chapter_count()}  |  Levels {first_level:,}-{last_level:,}")
            self.button("< All chapters",(25,111,150,36),self.atlas_open_chapters,21)
            self.text("Choose a region",188,120,23,GOLD)
            first = self.map_chapter*ATLAS_REGIONS_PER_CHAPTER
            entries = range(first,min(len(REGIONS),first+ATLAS_REGIONS_PER_CHAPTER))
        else:
            first_level,last_level = atlas_region_bounds(self.map_region)
            self.header(REGIONS[self.map_region][0],f"Region {self.map_region+1} of {len(REGIONS)}  |  Levels {first_level:,}-{last_level:,}  |  {self.saved['selected_bear']}")
            self.button("< All chapters",(25,111,150,36),self.atlas_open_chapters,21)
            self.button(f"< Chapter {self.map_chapter+1}",(184,111,169,36),lambda:self.atlas_open_chapter(self.map_chapter),21)
            first = first_level + self.map_level_page*ATLAS_CARDS_PER_PAGE
            entries = range(first,min(last_level+1,first+ATLAS_CARDS_PER_PAGE))
        self.draw_atlas_search()
        for i,index in enumerate(entries):
            rect=pygame.Rect(25+(i%2)*390,156+(i//2)*78,365,72)
            if self.map_view == "levels":
                self.atlas_level_card(rect,index,completed,progress)
            else:
                self.atlas_progress_card(rect,index,self.map_view=="chapters",completed,progress)
        if self.map_search_error:
            caption, color = self.map_search_error,UI_COLORS["Warning"]
        elif self.map_view == "chapters":
            caption,color = f"Chapter page {self.map_chapter_page+1}/{math.ceil(atlas_chapter_count()/ATLAS_CARDS_PER_PAGE)}   |   Gold: next adventure   |   Green: cleared",CREAM
        elif self.map_view == "regions":
            caption,color = "Explore any region to preview its levels. Locked levels cannot be played.",CREAM
        elif self.map_focus_level is not None:
            locked = self.map_focus_level > self.saved["unlocked_level"]
            caption,color = f"Level {self.map_focus_level:,} located" + (" - locked" if locked else " - select its card to play"),GOLD
        else:
            caption,color = "Choose an unlocked level to play. Gold marks your next adventure.",CREAM
        self.forecast_text(caption,400,550,750,20,color,True)
        self.button("Main menu" if self.map_view=="chapters" else "Back",(25,579,116,44),self.atlas_back,22)
        previous = "Previous" if self.map_view=="chapters" else "< Chapter" if self.map_view=="regions" else "< Region"
        following = "Next" if self.map_view=="chapters" else "Chapter >" if self.map_view=="regions" else "Region >"
        if self.map_view=="levels":
            first,last = atlas_region_bounds(self.map_region)
            if self.map_level_page>0:
                previous = "< Levels"
            if (self.map_level_page+1)*ATLAS_CARDS_PER_PAGE < last-first+1:
                following = "Levels >"
        self.button(previous,(150,579,115,44),(lambda:self.atlas_step(-1)) if self.atlas_can_step(-1) else None,21)
        self.button(following,(274,579,115,44),(lambda:self.atlas_step(1)) if self.atlas_can_step(1) else None,21)
        self.button("My progress",(398,579,119,44),self.map_to_progress,21)
        self.button("Play next",(526,579,119,44),self.resume_adventure,22)
        self.button("Shop",(654,579,121,44),lambda:self.show("shop"),22)

    def draw_shop(self):
        pending = self.saved["pending_shop"]
        chapter_end = self.is_chapter_end(pending)
        title = "Chapter complete! - Berry Shop" if chapter_end else "Region complete! - Berry Shop" if pending else "Berry Shop"
        available = self.skill_available()
        self.header(title, f"{self.saved['coins']:,} Berry Coins   |   {available} skill point{'s' if available!=1 else ''} available")
        departments=("Upgrades","Berry Magic","Bears","Accessories","Skill Trees")
        for index,department in enumerate(departments):
            label = department
            if department=="Skill Trees" and available:
                label += f" ({available})"
            x=25+151*index
            self.button(label,(x,108,145,46),lambda dep=department:self.select_department(dep),22)
            if self.shop_department==department:
                pygame.draw.rect(self.screen,GOLD,(x,108,145,46),2,border_radius=8)
            elif department=="Skill Trees" and self.skill_can_spend():
                pygame.draw.circle(self.screen,GOLD,(x+135,117),4)
        if self.shop_department=="Bears":
            self.draw_bears()
        elif self.shop_department=="Skill Trees":
            self.draw_skill_shop()
        elif self.shop_department in ("Upgrades","Berry Magic"):
            self.draw_rank_shop()
        else:
            self.draw_shop_items()
        if pending:
            self.button("View Level Results",(455,565,305,43),self.leave_region_shop)
            note = ("Chapter cleared - spend points if you like." if chapter_end and self.skill_can_spend()
                    else "Purchases and skill unlocks are optional.")
            self.forecast_text(note,40,578,400,20,GOLD)
        else:
            target = self.shop_return if self.shop_return in ("map","result","menu") else "menu"
            self.button("Back",(40,565,150,43),lambda:self.show(target))
            self.button("Main menu",(610,565,150,43),lambda:self.show("menu"))
        if self.skill_reset_pending:
            self.draw_skill_reset()

    def draw_rank_shop(self):
        magical = self.shop_department == "Berry Magic"
        rows = [("Magic "+n, 4, n) for n in MAGIC_BERRIES] if magical else [(n, ranks, n) for n, _, ranks, _, _, _ in RANKED_UPGRADES]
        if not magical: rows += [(r[0], 1, r[0]) for r in UPGRADES if r[0] in ("Poison Shield", "Weather Cloak", "Guardian Charm")]
        catalog = {r[0]:r for r in (MAGIC_UPGRADES if magical else UPGRADES)}
        pages = math.ceil(len(rows)/4)
        self.shop_page = min(self.shop_page, pages-1)
        self.button("Previous", (40,164,150,35), lambda:self.select_shop_page(self.shop_page-1) if self.shop_page>0 else None,20)
        self.text(f"Page {self.shop_page+1} / {pages}",400,172,24,center=True)
        self.button("Next", (610,164,150,35), lambda:self.select_shop_page(self.shop_page+1) if self.shop_page<pages-1 else None,20)
        for i,(key, maximum, label) in enumerate(rows[self.shop_page*4:self.shop_page*4+4]):
            y=211+i*80
            distinct=key in ("Poison Shield", "Weather Cloak", "Guardian Charm")
            rank=int(key in self.saved["upgrades"]) if distinct else self.upgrade_rank(key)
            item=catalog[key if distinct else f"{key} {min(rank+1,maximum)}"]
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40,y,720,72),border_radius=10)
            self.text(f"{label}  {rank}/{maximum}",57,y+4,25,GOLD)
            if magical:
                unit=MAGIC_RANK_VALUES[label][2]
                desc=f"{self.magic_value(label,rank):g}{unit} -> {self.magic_value(label,min(rank+1,maximum)):g}{unit}"
            elif distinct: desc=item[3]
            else:
                step,unit=next((r[4],r[5]) for r in RANKED_UPGRADES if r[0]==key)
                desc=f"{rank*step:g}{unit} -> {min(rank+1,maximum)*step:g}{unit}"
            self.text(desc,57,y+32,20)
            self.draw_hud_bar(57,y+59,420,rank/maximum,GOLD)
            action=None
            if rank>=maximum: text="MAX RANK"
            elif item[2]>self.saved["unlocked_level"]: text=f"Level {item[2]} | {item[1]:,}"
            else:
                text=f"Upgrade: {item[1]:,}"
                if self.saved["coins"]>=item[1]: action=lambda item=item:self.buy_or_equip(item,False)
            self.button(text,(520,y+13,221,46),action,20)
        self.text("Upgrade ranks unlock as your adventure progresses.",40,540,20,GOLD)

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
            self.forecast_text(name, 57, y + 8, 450, 30)
            self.text(description, 57, y + 40, 20)
            action = None
            if name in owned:
                label = "Owned"
                if accessory:
                    label = "Remove" if self.saved["equipped_accessory"] == name else "Equip"
                    action = lambda item=item: self.buy_or_equip(item, True)
            elif name in REGION_SCARVES and required not in self.saved["completed_levels"]:
                label = f"Clear level {required}"
            elif not accessory and RANK_PREREQUISITES.get(name) and RANK_PREREQUISITES[name] not in owned:
                label = "Buy previous rank first"
            elif required > self.saved["unlocked_level"]:
                label = f"Level {required} | {price:,} coins"
            else:
                label = f"Buy for {price:,} coins"
                if self.saved["coins"] >= price:
                    action = lambda item=item: self.buy_or_equip(item, accessory)
            self.button(label, (520, y + 13, 221, 46), action, 20)
        if accessory:
            self.text(f"Equipped: {self.saved['equipped_accessory'] or 'None'}", 40, 540, 20, GOLD)
        else:
            self.text("Your strongest basket and fastest paws apply automatically.", 40, 540, 20, GOLD)

    def select_department(self, department):
        self.skill_reset_pending = False
        if department != self.shop_department:
            self.shop_department = department
            self.shop_page = 0
        self.buttons.clear()

    def select_shop_page(self, page):
        self.shop_page = page
        self.buttons.clear()

    def draw_achievements(self):
        self.header("Achievements", f"{len(self.saved['achievements'])} of {len(REGIONS)+1} earned")
        offset = self.achievement_page * 5
        entries = list(REGIONS) + [(None,None,None,BANDIT_ACHIEVEMENT)]
        for index, region in enumerate(entries[offset:offset + 5], offset):
            y = 127 + (index - offset) * 82
            earned = region[3] in self.saved["achievements"]
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40, y, 720, 70), border_radius=10)
            self.forecast_text(region[3], 57, y + 8, 685, 30, GOLD if earned else CREAM)
            self.text("Earned" if earned else ("Secret encounter" if index == len(REGIONS) else f"Complete level {REGION_ENDS[index]}"), 57, y + 40, 20)
        self.button("Previous", (40, 552, 150, 43), (lambda: self.change_achievement_page(-1)) if self.achievement_page > 0 else None)
        self.button("Next", (200, 552, 150, 43), (lambda: self.change_achievement_page(1)) if self.achievement_page < len(REGIONS)//5 else None)
        self.button("Back", (610, 552, 150, 43), lambda: self.show("adventure"))

    def change_achievement_page(self, direction):
        self.achievement_page = max(0, min(len(REGIONS)//5, self.achievement_page + direction))


    def draw_play(self):
        self.screen.blit(self.scene, (0, 0))
        self.draw_weather()
        self.draw_trails()
        for obstacle in self.obstacles:
            if self.pickle_mode == "everything":
                pygame.draw.rect(self.screen, "#52723a", obstacle, border_radius=26)
                pygame.draw.rect(self.screen, "#8ebc54", obstacle.inflate(-6,-6), border_radius=23)
                for dy in (-17,0,17):
                    pygame.draw.circle(self.screen, "#52723a", (obstacle.centerx+7, obstacle.centery+dy), 3)
            else:
                pygame.draw.rect(self.screen, "#594638" if self.biome != 7 else "#e65c36", obstacle, border_radius=12)
                pygame.draw.rect(self.screen, GOLD if self.biome == 7 else INK, obstacle, 2, border_radius=12)
        if self.hazard is not None:
            center, warning = self.hazard
            pygame.draw.circle(self.screen, "#ffe36b", center, 65, 4)
            pygame.draw.circle(self.screen, "#ff8778", center, int(65 * warning / 1.3), 2)
        for fox in self.foxes:
            point = fox["competitor"]
            draw_fox(self.screen, point, fox["fox_facing"], fox["fox_walk"], fox["fox_stolen"], fox["variant"], self.pickle_mode)
            if fox["fox_escape"] > 0:
                self.text(fox["variant"]+"!", point.x, max(self.field.top, point.y-55), 20, GOLD, center=True)
        for position, kind, count in self.berries:
            if id(position) in self.cursed_berries:
                x, y = int(position.x), int(position.y)
                warning = self.cursed_berries[id(position)]
                radius = 20 + int(3 * math.sin(self.animation_time * 8))
                color = "#a8e9ff" if self.magic_effects["Frozen"] else "#d5a5ef"
                pygame.draw.circle(self.screen, color, (x, y), radius, 2)
                draw_berry(self.screen, position, kind, pickle_mode=self.pickle_mode, count=count)
                pygame.draw.line(self.screen, "#ff7777", (x-8,y-5), (x-2,y-2), 3)
                pygame.draw.line(self.screen, "#ff7777", (x+8,y-5), (x+2,y-2), 3)
                if warning < CURSED_BERRY_WARNING and warning > 0:
                    self.text("!", x, y-37, 24, color, center=True)
            else:
                draw_berry(self.screen, position, kind, pickle_mode=self.pickle_mode, count=count)
                if kind in (2,3,4) and self.has_skill("Berry Sense") and position.distance_to(self.position) <= 180:
                    pygame.draw.circle(self.screen, GOLD, position, max(23,berry_radius(count)+5), 2)
        if self.magic_berry is not None:
            position, kind, lifetime = self.magic_berry
            draw_magic_berry(self.screen, position, kind, self.animation_time, self.pickle_mode)
            if self.has_skill("Magic Sense"):
                self.text("MAGIC", position.x, position.y-42, 20, GOLD, center=True)
        if self.magic_effects["Magnet"]:
            pygame.draw.circle(self.screen, MAGIC_BERRIES["Magnet"][0], self.position, 48, 2)
        # A soft ring stays visible even when the bear flashes out briefly.
        if self.invulnerable > 0:
            pygame.draw.circle(self.screen, "#fff4d5", self.position, 38, 2)
        if self.invulnerable <= 0 or int(self.invulnerable * 10) % 3 != 0:
            draw_bear(self.screen, self.position, self.saved["equipped_accessory"],
                      self.saved["selected_bear"], self.walk_phase, self.pickle_mode)
        if self.invulnerable > 0:
            self.text(f"Protected {self.invulnerable:.1f}s", self.position.x,
                      max(self.field.top + 45, self.position.y - 50), 20, CREAM, center=True)
        self.draw_particles()
        if self.dev_hitboxes:
            pygame.draw.circle(self.screen, "#a3e8a1", self.position, 30, 1)
            for point, kind, count in self.berries:
                pygame.draw.circle(self.screen, "#ff8778", point, berry_radius(count), 1)
            for fox in self.foxes:
                pygame.draw.circle(self.screen, "#ffcf68", fox["competitor"], round(FOX_COLLISION_RADIUS*FOX_VARIANTS[fox["variant"]][0]), 1)
            for obstacle in self.obstacles:
                pygame.draw.rect(self.screen, "#ff8778", obstacle.inflate(34,34), 1)
        for position, value, age in self.messages:
            points_color = UI_COLORS["Warning"] if value < 0 else GOLD
            self.text(f"{value:+}", position.x, position.y - 30 - age * 38,
                      24, points_color, center=True)
        if self.biome in (4, 9, 16, 18, 19):
            shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
            shade.fill((12, 15, 35, 150))
            radius = 220 if "Explorer Lantern" in self.saved["upgrades"] else 125
            radius += 55 * (self.saved["selected_bear"] == "Moon Bear") + 45 * (self.saved["equipped_accessory"] == "Woodland Lantern")
            radius += 15 * self.upgrade_rank("Night Vision")
            pygame.draw.circle(shade, (0, 0, 0, 0), self.position, radius)
            self.screen.blit(shade, self.field.topleft, self.field)
        labels = {"relaxation": "Relaxation Mode", "speed": "Speed Run", "survival": "Survival Mode"}
        label = labels.get(self.mode, f"Endless round {self.endless_round}" if self.endless else f"{self.level}. {LEVELS[self.level - 1][0]}")
        if self.mode == "secret":
            label = SECRET_TRAILS[self.secret_id][1]
        if self.portrait:
            self.draw_portrait_hud(label)
            self.draw_hazard_alert()
            return
        self.forecast_text(label, 22, 13, 365, 30)
        if self.mode in ("relaxation", "speed"):
            self.text(f"Combo: {self.combo}", 410, 17, 20, GOLD)
        else:
            # Keep low health visible while gently pulsing the last heart.
            pulse = self.hearts == 1 and int(self.animation_time * 4) % 2 == 0
            draw_hearts(self.screen, self.hearts, self.initial_hearts,
                        410, 10, pulse)
            self.text(f"Combo: {self.combo}", 410, 36, 20, GOLD)
        self.text(f"{self.score:,} points" if self.mode in labels else f"{self.score:,} / {self.target:,} points", 22, 50)
        self.text(f"+{self.round_coins} coins", 299, 50, 24, GOLD)
        self.button("II Pause", (670, 24, 110, 40), self.pause_game, 24)
        # Gold score progress is separate from the colored time-remaining bar.
        if self.mode in ("adventure", "endless", "secret"):
            self.text("Goal", 22, 79, 20, GOLD)
            self.draw_hud_bar(72, 83, 706, self.score / self.target, GOLD)
        self.draw_timer_display()
        if self.finale:
            _, _, required, objective = self.finale
            progress = min(required, self.finale_progress())
            color = "#96d48a" if progress >= required else GOLD
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (18, 574, 764, 48), border_radius=7)
            self.text(f"{'SECRET' if self.mode == 'secret' else 'FINALE'}: {objective}", 30, 577, 24, color)
            self.text(f"{progress}/{required}", 680, 577, 30, color)
            self.draw_hud_bar(30, 607, 740, progress / required, color)
        # Power-up countdowns sit over the top edge of the playing field.
        for index, (kind, remaining) in enumerate((item for item in self.magic_effects.items() if item[1] > 0)):
            x = 30 + (index%4)*184
            y = 116 + (index//4)*39
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (x,y,174,36), border_radius=7)
            label = "Rainbow x2" if kind == "Rainbow" else kind
            self.text(f"{label}  {math.ceil(remaining)}s", x+8, y+4, 20, CREAM)
            pygame.draw.rect(self.screen, UI_COLORS["Progress Track"], (x+8,y+28,158,5), border_radius=2)
            pygame.draw.rect(self.screen, MAGIC_BERRIES[kind][0],
                             (x+8,y+28,int(158*min(1,remaining/max(.001,self.magic_capacity[kind]))),5), border_radius=2)
        if self.cursed_notice > 0 and self.saved.get("hazard_alerts", True):
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (220,195,360,30), border_radius=8)
            self.text("Cursed pickles may chase you!" if self.pickle_mode in ("spoiled","everything") else "Cursed berries may chase you!", 400, 199, 24, "#d5a5ef", center=True)
        if self.magic_notice_timer > 0:
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (235,162,330,28), border_radius=8)
            self.text(self.magic_notice, 400, 167, 20, GOLD, center=True)

        self.draw_hazard_alert()

    def draw_portrait_hud(self, title):
        """Keep the thumb play area clear and put round controls above it."""
        self.text(title, 14, 10, 30 if self.fonts[30].size(title)[0] < 342 else 24)
        self.button("Pause", (362, 5, 90, 52), self.pause_game, 24)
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
        draw_bear(self.screen, (400,174), self.saved["equipped_accessory"], self.saved["selected_bear"], pickle_mode=self.pickle_mode)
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
            self.text(f"Time remaining: {self.remaining:.2f}s", 400, 365, 24, center=True)
        if self.mode == "speed":
            self.button("Global Scoreboard", (555, 416, 215, 46), self.open_global_scores, 20)
        self.button("Play again", (260, 416, 280, 46), lambda: self.begin_mode(self.mode))
        self.button("Game modes", (260, 475, 280, 46), lambda: self.show("modes"))
        self.button("Main menu", (260, 534, 280, 46), lambda: self.show("menu"))

    def draw_regional_result(self):
        result = self.saved["regional_result"]
        level = result["level"]
        self.button("Regional rankings", (595, 475, 183, 45), self.open_global_scores, 20)
        finale = FINALES[level]
        last = level == len(LEVELS)
        self.header("Adventure complete!" if last else "Chapter complete!" if self.is_chapter_end(level) else "Region complete!",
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
        self.text("All regions completed!" if last else "Next chapter unlocked!" if self.is_chapter_end(level) else "Next region unlocked!", 400, 448, 24, GOLD, center=True)
        self.button("Finish adventure" if last else "Continue to next chapter" if self.is_chapter_end(level) else "Continue to next region", (220, 475, 360, 45),
                    lambda: self.leave_regional_result("menu" if last else "next"))
        self.button("Replay level", (145, 540, 245, 45), lambda: self.leave_regional_result("replay"))
        self.button("World map", (410, 540, 245, 45), lambda: self.leave_regional_result("map"))

    def draw_secret_result(self):
        anchor = self.secret_id
        trail = SECRET_TRAILS[anchor]
        self.header("Secret discovered!" if self.won else "The trail awaits...", trail[1])
        draw_bear(self.screen, (400,174), self.saved["equipped_accessory"], trail[0])
        self.text(f"{self.score:,} points  |  +{self.round_coins:,} coins",400,234,36,center=True)
        self.text(f"Time remaining: {self.remaining:.2f}s",400,280,24,center=True)
        self.text(f"{trail[6]}: {min(trail[5],self.finale_progress())}/{trail[5]}",400,310,24,GOLD,center=True)
        self.text(f"First-clear bonus: +{self.secret_reward:,} coins" if self.secret_reward else
                  ("Already cleared - bonus collected" if self.won else "Try again whenever you like."),
                  400,350,26,GOLD,center=True)
        self.button("Replay hidden trail",(240,410,320,45),lambda:self.start_secret(anchor) if self.secret_eligible(anchor) else self.show("map"))
        self.button("Hidden Trail Journal",(240,465,320,45),lambda:self.show("secret_journal"))
        self.button("World map",(240,520,320,45),lambda:self.show("map"))

    def draw_result(self):
        if self.mode == "secret":
            self.draw_secret_result()
            return
        if self.mode in ("relaxation", "speed", "survival"):
            self.draw_bonus_result()
            return
        title = "Adventure complete!" if len(self.saved["completed_levels"]) == len(LEVELS) and self.won and not self.endless else (
            "Level complete!" if self.won else ("Out of hearts!" if self.hearts <= 0 else "Time's up!")
        )
        self.header(title, self.finale[0] if self.finale else LEVELS[self.level - 1][0])
        draw_bear(self.screen, (400, 174), self.saved["equipped_accessory"], self.saved["selected_bear"], pickle_mode=self.pickle_mode)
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
        if self.mode == "adventure":
            self.button("Level rankings", (555, 475, 215, 46), self.open_global_scores, 20)
        self.button("New endless run" if self.endless else ("Retry in Cozy" if getattr(self, "mercy_triggered", False) else "Replay level"), (260, 475, 280, 46), self.begin_endless if self.endless else lambda: self.start_level(self.level))
        if self.won and self.mode == "adventure" and self.secret_eligible(self.level):
            self.button("A hidden trail...", (555, 416, 220, 46), lambda:self.start_secret(self.level), 24)
        self.button("Shop", (260, 534, 135, 46), lambda: self.show("shop"))
        self.button("World map", (405, 534, 135, 46), lambda: self.show("map"))

    def dismiss_mercy(self):
        self.mercy_popup = False
        self.buttons.clear()

    def draw_mercy_popup(self):
        # hehe: five attempts later, the bear needs emotional support.
        self.buttons.clear()
        shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 175))
        self.screen.blit(shade, (0, 0))
        pygame.draw.rect(self.screen, UI_COLORS["Panel"], (110, 105, 580, 430), border_radius=18)
        pygame.draw.rect(self.screen, GOLD, (110, 105, 580, 430), 3, border_radius=18)
        draw_bear(self.screen, (400, 182), self.saved["equipped_accessory"], self.saved["selected_bear"])
        tear_y = 180 + int((self.animation_time * 36) % 22)
        pygame.draw.ellipse(self.screen, "#83ceef", (385, tear_y, 5, 9))
        self.text("WAP WAP!", 400, 245, 42, GOLD, center=True)
        self.text("Not able to pass this level?", 400, 305, 28, center=True)
        self.text("Let me give you a hand.", 400, 339, 28, center=True)
        self.text(f"{self.mercy_previous}  ->  Cozy", 400, 389, 30, GOLD, center=True)
        self.button("Okay, I'll try again!", (220, 448, 360, 52), self.dismiss_mercy)

    def draw(self):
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
            "display": self.draw_display, "level_intro": self.draw_level_intro, "secret_journal": self.draw_secret_journal,
        }
        self.phone_active = bool(self.phone.active)
        self.phone_rows.clear()
        self.phone_heading = ""
        self.phone_subtitle = ""
        self.resize_round()
        screens[self.state]()
        if self.warning and self.state != "play":
            self.text(self.warning, 400, 612, 20, GOLD, center=True)
        if self.dev_backup is not None:
            self.text("DEV TEST - not saved", 8, 2, 20, "#a3e8a1")
            if self.dev_stats:
                self.text(f"FPS {self.clock.get_fps():.1f}", 650, 2, 20, GOLD)
            if self.dev_open:
                self.phone_rows.clear()
                self.draw_dev()
        if self.focus_paused and self.state == "play" and not self.dev_open:
            self.buttons.clear()
            self.phone_rows.clear()
            self.phone_heading = "Game paused"
            self.phone_subtitle = ""
            shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
            shade.fill((0, 0, 0, 145))
            self.screen.blit(shade, (0, 0))
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (190,180,420,280), border_radius=12)
            self.text("Game Paused",400,200,42,center=True)
            self.text("Tap Resume to continue" if self.phone_active else "Space or Esc to resume",400,258,24,GOLD,center=True)
            self.button("Resume",(270,305,260,48),self.resume_focus)
            self.button("Finish Session" if self.mode in ("relaxation", "speed", "survival") else "Leave Level",(270,370,260,48),self.leave_paused_game)
        if self.state == "result" and getattr(self, "mercy_popup", False):
            self.phone_rows.clear()
            self.phone_heading = "A helping paw"
            self.phone_subtitle = ""
            self.draw_mercy_popup()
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
        self.render_phone()

    def mobile_page(self):
        if self.state == "shop" and self.skill_reset_pending:
            return "skill_reset"
        if self.dev_open:
            return "developer"
        if self.state == "play" and self.focus_paused:
            return "pause"
        if self.state == "result" and getattr(self, "mercy_popup", False):
            return "mercy"
        return self.state

    def render_phone(self):
        if not self.phone_active:
            self.phone_snapshot = None
            return
        page = self.mobile_page()
        snapshot = (page, self.phone_heading, self.phone_subtitle, tuple(self.phone_rows), self.name_error, self.warning)
        if snapshot != self.phone_snapshot:
            self.phone_snapshot = snapshot
            self.phone.render(json.dumps(snapshot))

    def handle_phone_input(self):
        for page, kind, value in json.loads(str(self.phone.take())):
            if page != self.mobile_page():
                continue
            if kind == "choose" and 0 <= value < len(self.buttons):
                self.buttons[value][1]()
                break
            if kind == "search" and page == "map":
                self.map_search_text = str(value)[:8]
                self.atlas_submit_search()
                break
            if kind == "name" and page == "new_player":
                self.new_name = value[:20]
                self.create_player()
            elif kind == "back" and page == "new_player":
                self.show("players")
            elif page == "play":
                if kind == "steer" and self.field.collidepoint(value):
                    self.touch_target = tuple(value)
                elif kind == "tap":
                    for rect, action in self.buttons:
                        if rect.collidepoint(value):
                            action()
                            break

    # KEYBOARD AND MOUSE INPUT
    # Menu clicks and the hidden teleport are handled here. Held movement keys are read in update_play.
    def handle_event(self, event):
        if self.state == "result" and getattr(self, "mercy_popup", False):
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE, pygame.K_ESCAPE):
                    self.dismiss_mercy()
                return
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if pygame.Rect(220, 448, 360, 52).collidepoint(self.mouse_on_picture(event.pos)):
                    self.dismiss_mercy()
                return
        if event.type == pygame.VIDEORESIZE and not self.phone_active and not self.selecting_startup_player and self.saved["display_mode"] == "Windowed":
            self.saved["window_size"] = list(event.size)
            self.save()
        if event.type in (getattr(pygame, "WINDOWFOCUSLOST", -1), getattr(pygame, "WINDOWMINIMIZED", -2)) and self.state == "play":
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
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_ESCAPE, pygame.K_SPACE):
                    self.resume_focus()
                return
            if self.state == "play" and event.key in (pygame.K_SPACE, pygame.K_ESCAPE):
                self.pause_game()
                return
            if self.state == "map" and self.atlas_key(event):
                return
            if self.state == "level_intro":
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    self.begin_prepared_level()
                elif event.key == pygame.K_ESCAPE:
                    self.cancel_level_intro()
                return
        if event.type == pygame.QUIT:
            if self.state == "play":
                self.finish(False, True)
            self.running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_position = self.mouse_on_picture(event.pos)
            if self.state == "map" and not pygame.Rect(506,111,195,36).collidepoint(mouse_position):
                self.map_search_active = False
            for rect, action in self.buttons:
                if rect.collidepoint(mouse_position):
                    action()
                    break
        elif event.type == pygame.TEXTINPUT and self.state == "new_player":
            self.new_name = (self.new_name + event.text)[:20]
            self.name_error = ""
        elif event.type == pygame.KEYDOWN:
            if self.state == "shop" and self.skill_reset_pending:
                if event.key == pygame.K_ESCAPE:
                    self.cancel_skill_reset()
                # Confirm only by pressing the explicitly labelled reset button.
                return
            if self.state == "shop" and self.saved["pending_shop"] and event.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_KP_ENTER):
                if event.key != pygame.K_ESCAPE:
                    self.leave_region_shop()
                return
            if self.state == "regional_result" and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.leave_regional_result("next" if self.saved["regional_result"]["level"] < len(LEVELS) else "menu")
                return
            if self.state == "menu" and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.show("modes")
            elif self.state == "modes" and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.resume_adventure()
            elif event.key == pygame.K_ESCAPE:
                if self.state == "regional_result":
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
                elif self.state == "players":
                    self.show("menu")
                elif self.state in ("leaderboard", "achievements", "statistics", "secret_journal"):
                    self.show("adventure")
                elif self.state in ("new_player", "delete_player"):
                    self.show("players")
                elif self.state == "menu":
                    self.running = False
                else:
                    self.show("menu")
            elif event.key == pygame.K_x and self.state == "play" and self.dev_backup is not None and self.owner_can_test():
                # The secret X key jumps to a random berry when one is available.
                fresh_positions = [position for position, kind, _ in self.berries if kind != SPOILED_BERRY]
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
            if self.dev_backup is not None and not self.owner_can_test():
                self.exit_dev()
            if self.phone_active:
                self.handle_phone_input()
            if not (self.state == "play" and (self.focus_paused or self.dev_open)):
                self.animation_time += elapsed
            was_playing = self.state == "play" and not self.dev_open and not self.focus_paused
            for event in pygame.event.get():
                if self.phone_active and self.state == "new_player" and event.type in (pygame.KEYDOWN, pygame.TEXTINPUT):
                    continue
                self.handle_event(event)
                if not self.running:
                    break
            if self.running:
                if not self.phone_active and self.state == "play" and not self.focus_paused and not self.dev_open and self.saved["controls"] != "Keyboard":
                    if not pygame.mouse.get_focused() or not self.field.collidepoint(self.mouse_on_picture(pygame.mouse.get_pos())):
                        self.pause_game()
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
