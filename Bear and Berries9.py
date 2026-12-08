"""
#Bears and Berries is a casual berry-collecting game. 
#The player controls a bear that moves around the playfield to pick up berries before time runs out.
#Each level has a point target, and the player can earn coins to buy upgrades and accessories in the shop.
"""

# TABLE OF CONTENTS
# WINDOW AND SAVE FILE
# COLOR PALETTES
# LEVEL TARGETS AND TIMES
# REGIONS AND ACHIEVEMENTS
# BERRY VALUES AND RARITY
# SHOP PRICES AND UNLOCKS
# SAVE DATA
# PLAYER PROFILES AND LEADERBOARD
# MUSIC AND SOUND
# BEAR AND BERRY SHAPES
# LEVEL SETUP AND SPAWNING
# RESULTS AND REWARDS
# SHOP AND AUDIO ACTIONS
# MOVEMENT, TIMER, AND PICKUPS
# SCENERY AND WEATHER
# MENUS, MAP, AND SCOREBOARD
# KEYBOARD AND MOUSE INPUT
# STARTUP

import json
import math
import random
from array import array
from pathlib import Path

import pygame


# WINDOW AND SAVE FILE
# The game draws at this size, then scales the picture to fit the window.
WIDTH, HEIGHT = 800, 640
GAME_TITLE = "Bears and Berries"
FIELD = pygame.Rect(18, 110, 764, 512)
SAVE_PATH = Path(__file__).resolve().with_name("bear_save.json")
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
    ("Sunny Meadow", 500, 60),
    ("Birch Woodland", 750, 55),
    ("Pine Forest", 1000, 50),
    ("Willow Creek", 1250, 50),
    ("Maple Grove", 1500, 50),
    ("Golden Valley", 1750, 50),
    ("Pumpkin Hollow", 2000, 45),
    ("Amber Forest", 2250, 45),
    ("Snowflake Woods", 2500, 50),
    ("Frozen Creek", 2750, 50),
    ("Frostbite Mountain", 3000, 45),
    ("Crystal Cavern", 3250, 45),
    ("Enchanted Woods", 3500, 50),
    ("Mushroom Kingdom", 3750, 50),
    ("Fairy Grove", 4000, 45),
    ("Mystic Forest", 4250, 45),
    ("Moonlight Meadow", 4500, 50),
    ("Starlight Lake", 4750, 50),
    ("Aurora Valley", 5000, 45),
    ("Legendary Berry Sanctuary", 6000, 60),
]

# REGIONS AND ACHIEVEMENTS
# Each region covers four levels. Achievements are awarded on the fourth level of each region.
# Region name, ground color, tree color, and achievement.
REGIONS = [
    ("The Green Woodlands", *REGION_COLORS["The Green Woodlands"], "Woodland Explorer"),
    ("The Autumn Valley", *REGION_COLORS["The Autumn Valley"], "Autumn Adventurer"),
    ("The Frozen Mountains", *REGION_COLORS["The Frozen Mountains"], "Snow Bear"),
    ("The Magical Forest", *REGION_COLORS["The Magical Forest"], "Magical Forager"),
    ("The Celestial Wilderness", *REGION_COLORS["The Celestial Wilderness"], "Legendary Berry Master"),
]

# BERRY VALUES AND RARITY
# The last number is a relative weight. A larger weight makes that berry more common.
# Berry name, color, points, and relative spawn weight.
BERRIES = [
    ("Gooseberry", BERRY_COLORS["Gooseberry"], 10, 45),
    ("Blueberry", BERRY_COLORS["Blueberry"], 25, 25),
    ("Golden Berry", BERRY_COLORS["Golden Berry"], 50, 15),
    ("Cloudberry", BERRY_COLORS["Cloudberry"], 75, 10),
    ("Blackberry", BERRY_COLORS["Blackberry"], 100, 5),
    ("Spoiled Berry", BERRY_COLORS["Spoiled Berry"], -50, 0),
]
SPOILED_BERRY = len(BERRIES) - 1
FIRST_SPOILED_LEVEL = 3
SPOILED_SPAWN_WEIGHT = 8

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
]
ACCESSORIES = [
    ("Red Scarf", 75, 1, "A warm scarf for the trail"),
    ("Explorer Hat", 150, 5, "A wide-brimmed woodland hat"),
    ("Golden Crown", 500, 12, "A crown for a berry champion"),
]


# SAVE DATA
# The save file sits beside this script. These are the starting values for a new game.
def new_save():
    return {
        "coins": 0, "high_score": 0, "unlocked_level": 1,
        "completed_levels": [], "best_scores": {}, "upgrades": [],
        "accessories": [], "equipped_accessory": None, "achievements": [],
        "music": True, "sound": True,
    }


def load_profiles(path):
    """Migrate a single-player save into the default Player profile."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"Player": new_save()}, "Player", ""
    except (OSError, ValueError):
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


def normalize_player(data):
    """Fill in missing and invalid fields from older player records."""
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
        if index * 4 in saved["completed_levels"]
    ]
    for key in ("music", "sound"):
        if type(data.get(key)) is bool:
            saved[key] = data[key]
    return saved


def write_save(path, saved):
    """Replace the old save only after writing the new one in full."""
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(saved, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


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


class Audio:
    def __init__(self):
        self.music = None
        self.effects = []
        self.win = None
        self.channel = None
        mixer = pygame.mixer.get_init()
        if mixer is None or mixer[1] != -16:
            return
        melody = [262, 330, 392, 440, 392, 330, 294, 0,
                  294, 349, 440, 523, 440, 349, 330, 0,
                  262, 330, 392, 494, 440, 392, 330, 0,
                  349, 330, 294, 330, 262, 196, 262, 0]
        self.music = synthesize([(note, 0.30) for note in melody], 0.13)
        self.effects = [
            synthesize([(pitch, 0.08), (pitch * 1.25, 0.13)], 0.24)
            for pitch in (390, 480, 580, 690, 820)
        ]
        self.effects.append(synthesize([(240, 0.10), (160, 0.18)], 0.24))
        self.win = synthesize([(523, 0.13), (659, 0.13), (784, 0.32)], 0.25)
        pygame.mixer.set_reserved(1)
        self.channel = pygame.mixer.Channel(0)

    def set_music(self, enabled):
        if self.channel is None:
            return
        if enabled and not self.channel.get_busy():
            self.channel.play(self.music, loops=-1)
        elif not enabled:
            self.channel.stop()


# BEAR AND BERRY SHAPES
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


def draw_bear(screen, position, accessory):
    x, y = map(int, position)
    fur, dark, muzzle = BEAR_COLORS["Brown Coat"]
    pygame.draw.ellipse(screen, BEAR_COLORS["Shadow"], (x - 25, y + 17, 50, 13))
    pygame.draw.ellipse(screen, dark, (x - 21, y - 4, 42, 30))
    pygame.draw.ellipse(screen, fur, (x - 18, y - 5, 36, 29))
    for side in (-1, 1):
        pygame.draw.circle(screen, dark, (x + side * 16, y - 20), 9)
        pygame.draw.circle(screen, muzzle, (x + side * 16, y - 20), 5)
    pygame.draw.circle(screen, fur, (x, y - 7), 20)
    pygame.draw.ellipse(screen, muzzle, (x - 11, y - 4, 22, 13))
    pygame.draw.circle(screen, INK, (x, y - 1), 3)
    for side in (-1, 1):
        pygame.draw.circle(screen, INK, (x + side * 8, y - 11), 2)
    if accessory == "Red Scarf":
        pygame.draw.rect(screen, BEAR_COLORS["Red Scarf"], (x - 16, y + 10, 32, 6), border_radius=3)
        pygame.draw.rect(screen, BEAR_COLORS["Red Scarf"], (x + 7, y + 13, 8, 12), border_radius=2)
    elif accessory == "Explorer Hat":
        pygame.draw.rect(screen, BEAR_COLORS["Explorer Hat"][0], (x - 13, y - 34, 26, 13), border_radius=4)
        pygame.draw.ellipse(screen, BEAR_COLORS["Explorer Hat"][1], (x - 23, y - 25, 46, 8))
    elif accessory == "Golden Crown":
        pygame.draw.polygon(screen, GOLD, [
            (x - 15, y - 22), (x - 17, y - 35), (x - 8, y - 30),
            (x, y - 39), (x + 8, y - 30), (x + 17, y - 35), (x + 15, y - 22),
        ])


class Game:
    def __init__(self, save_path=SAVE_PATH):
        pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
        self.screen = pygame.Surface((WIDTH, HEIGHT))
        pygame.display.set_caption(GAME_TITLE)
        self.clock = pygame.time.Clock()
        self.fonts = {n: pygame.font.Font(None, n) for n in (20, 24, 30, 42, 58)}
        self.audio = Audio()
        self.save_path = save_path
        self.profiles, self.player_name, self.warning = load_profiles(save_path)
        self.saved = self.profiles[self.player_name]
        self.player_page = 0
        self.board_page = 0
        self.new_name = ""
        self.name_error = ""
        self.player_to_delete = None
        self.saving = not self.warning
        self.audio.set_music(self.saved["music"])
        self.state = "players"
        self.page = 0
        self.shop_page = 0
        self.level = 1
        self.buttons = []
        self.running = True
        self.session_score = 0
        self.animation_time = 0
        self.scene = pygame.Surface((WIDTH, HEIGHT))
        rng = random.Random(41)
        self.decorations = [(rng.randrange(34, 766), rng.randrange(125, 608))
                            for _ in range(80)]
        self.weather = [(rng.random(), rng.random(), rng.random()) for _ in range(64)]
        self.save()

    def save(self):
        if self.saving:
            try:
                write_save(self.save_path, {
                    "active_profile": self.player_name,
                    "profiles": self.profiles,
                })
                self.warning = ""
            except OSError:
                self.warning = "Progress is in memory. Check the save folder permissions."

    def show(self, state):
        if self.state == "new_player":
            pygame.key.stop_text_input()
        if state == "shop":
            self.shop_return = self.state
        self.state = state
        self.buttons.clear()

    # PLAYER PROFILES AND LEADERBOARD
    # Each player gets their own progress, shop purchases, and audio settings.
    def switch_player(self, name, save_selection=True):
        self.player_name = name
        self.saved = self.profiles[name]
        self.session_score = 0
        self.page = (self.saved["unlocked_level"] - 1) // 4
        self.shop_page = 0
        self.audio.set_music(self.saved["music"])
        if save_selection:
            self.save()
        self.show("menu")

    def confirm_delete_player(self, name):
        if self.saving and len(self.profiles) > 1 and name in self.profiles:
            self.player_to_delete = name
            self.show("delete_player")

    def delete_player(self):
        name = self.player_to_delete
        if not self.saving or len(self.profiles) <= 1 or name not in self.profiles:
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
    def start_level(self, level):
        if not 1 <= level <= self.saved["unlocked_level"]:
            return
        self.level = level
        self.page = (level - 1) // 4
        # Level numbers start at 1, but list positions start at 0.
        _, self.target, self.remaining = LEVELS[level - 1]
        owned = self.saved["upgrades"]
        if "Extra Time" in owned:
            self.remaining += 10

        self.multiplier = 1
        baskets = (
            ("Berry Basket", 1.10),
            ("Large Basket", 1.25),
            ("Golden Basket", 1.50),
            ("Legendary Basket", 2),
        )
        for name, bonus in baskets:
            if name in owned:
                self.multiplier = max(self.multiplier, bonus)

        self.speed = 270
        if "Magical Paws" in owned:
            self.speed *= 1.4
        elif "Swift Paws" in owned:
            self.speed *= 1.2
        self.position = pygame.Vector2(FIELD.center)
        self.score = 0
        self.round_coins = 0
        self.spawn_timer = 0
        self.berries = []
        self.messages = []
        # Seconds between spawn attempts. Later levels spawn faster and allow more berries on screen.
        self.spawn_interval = max(0.23, 0.86 - 0.033 * (level - 1))
        self.berry_limit = 17 + level * 2
        for _ in range(16 + level * 2):
            self.spawn_berry()
        self.make_scene(self.page)
        self.show("play")

    def spawn_berry(self):
        weights = [berry[3] for berry in BERRIES]
        # Later regions carry a few more rare berries as well as denser crops.
        region = (self.level - 1) // 4
        weights[0] -= region * 5
        weights[2] += region * 2
        weights[3] += region * 2
        weights[4] += region
        if self.level >= FIRST_SPOILED_LEVEL:
            weights[SPOILED_BERRY] = SPOILED_SPAWN_WEIGHT
        for _ in range(12):
            position = pygame.Vector2(random.randrange(FIELD.left + 25, FIELD.right - 25),
                                      random.randrange(FIELD.top + 31, FIELD.bottom - 25))
            if (position.distance_to(self.position) > 35 and
                    all(position.distance_to(berry[0]) > 24 for berry in self.berries)):
                kind = random.choices(range(len(BERRIES)), weights)[0]
                self.berries.append((position, kind))
                return

    # RESULTS AND REWARDS
    # A clear unlocks the next level. The round's coins and best score are recorded here.
    def finish(self, won, abandoned=False):
        self.achievement = ""
        best = self.saved["best_scores"]
        key = str(self.level)
        best[key] = max(best.get(key, 0), self.score)
        self.session_score += self.score
        self.saved["high_score"] = max(self.saved["high_score"], self.score)
        self.saved["coins"] += self.round_coins
        if won:
            completed = self.saved["completed_levels"]
            if self.level not in completed:
                completed.append(self.level)
                completed.sort()
                if self.level % 4 == 0:
                    self.achievement = REGIONS[self.page][3]
                    self.saved["achievements"].append(self.achievement)
            next_level = min(self.level + 1, len(LEVELS))
            self.saved["unlocked_level"] = max(self.saved["unlocked_level"], next_level)
            if self.audio.win and self.saved["sound"]:
                self.audio.win.play()
        self.won = won
        self.save()
        self.show("map" if abandoned else "result")

    # SHOP AND AUDIO ACTIONS
    # These methods change saved settings, spend coins, and equip accessories.
    def toggle_audio(self, key):
        self.saved[key] = not self.saved[key]
        self.audio.set_music(self.saved["music"])
        if key == "sound" and self.saved["sound"] and self.audio.effects:
            self.audio.effects[0].play()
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
        if self.saved["unlocked_level"] >= required and self.saved["coins"] >= price:
            self.saved["coins"] -= price
            owned.append(name)
            if accessory:
                self.saved["equipped_accessory"] = name
            self.save()

    # MOVEMENT, TIMER, AND PICKUPS
    # This update runs each frame during play. It also handles the magnet and floating score messages.
    def update_play(self, elapsed, movement_time):
        self.remaining = max(0, self.remaining - elapsed)
        if not self.remaining:
            self.finish(False)
            return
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
        if movement:
            # Keep diagonal movement at the same speed as straight movement.
            self.position += movement.normalize() * self.speed * movement_time
            self.keep_bear_in_field()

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

        magnet = "Berry Magnet" in self.saved["upgrades"]
        # Loop over a copy so we can remove collected berries from the game list.
        for berry in self.berries.copy():
            position, kind = berry
            distance = self.position.distance_to(position)
            spoiled = kind == SPOILED_BERRY
            if magnet and not spoiled and 30 < distance < 105:
                pull = min(distance, 170 * movement_time)
                position += (self.position - position) * (pull / distance)
                distance = self.position.distance_to(position)
            if distance <= 30:
                self.berries.remove(berry)
                berry_points = BERRIES[kind][2]
                if spoiled:
                    points = berry_points
                else:
                    points = round(berry_points * self.multiplier)
                    # Coin rewards follow the order of the five fresh berries.
                    self.round_coins += (2, 3, 5, 7, 10)[kind]
                self.score = max(0, self.score + points)
                self.messages.append((position, points, 0))
                if self.audio.effects and self.saved["sound"]:
                    self.audio.effects[kind].play()
                if self.score >= self.target:
                    self.finish(True)
                    break

    def keep_bear_in_field(self):
        self.position.x = max(FIELD.left + 25, min(FIELD.right - 25, self.position.x))
        self.position.y = max(FIELD.top + 39, min(FIELD.bottom - 30, self.position.y))

    # SCENERY AND WEATHER
    # The scenery is drawn once per round. Weather is animated separately every frame.
    def make_scene(self, region):
        _, ground, trees, _ = REGIONS[region]
        self.scene.fill(UI_COLORS["Background"])
        pygame.draw.rect(self.scene, ground, FIELD, border_radius=24)
        for x, y in self.decorations:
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
        for index, y in enumerate(range(176, 600, 100)):
            for x in (47 + index % 2 * 9, 751 - index % 2 * 9):
                pygame.draw.rect(self.scene, SCENERY_COLORS["Tree Trunk"], (x - 3, y, 7, 15))
                for offset in (10, 0, -10):
                    top = y - 27 + offset
                    pygame.draw.polygon(self.scene, trees, [(x, top), (x - 18, top + 23),
                                                           (x + 18, top + 23)])

    def draw_weather(self):
        time = self.animation_time
        region = (self.level - 1) // 4
        if region == 4:
            for band in range(3):
                points = [(x, 150 + band * 9 + 13 * math.sin(x / 110 + time * 0.6 + band))
                          for x in range(29, 778, 11)]
                pygame.draw.lines(self.screen, SCENERY_COLORS["Aurora"][band], False, points, 3)
            flight = (time % 5.5) / 0.65
            if flight < 1:
                x, y = 190 + flight * 400, 153 + flight * 115
                pygame.draw.line(self.screen, CREAM, (x - 42, y - 13), (x, y), 2)
        for index, (seed_x, seed_y, phase) in enumerate(self.weather):
            x = FIELD.left + 12 + (seed_x * 730 + 14 * math.sin(time + phase * 7)) % 730
            y = FIELD.top + 10 + (seed_y * 480 + time * (17 + phase * 19)) % 480
            rain = (region == 0 and (self.level in (2, 4) or int(time / 8) % 3 == 2))
            rain = rain or (region == 1 and index < 24 and int(time / 6) % 2 == 1)
            if rain:
                y = FIELD.top + 10 + (seed_y * 470 + time * 250) % 470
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
        game_x = (x - picture.left) * WIDTH // picture.width
        game_y = (y - picture.top) * HEIGHT // picture.height
        return (game_x, game_y)

    def button(self, label, rect, action=None, size=24):
        rect = pygame.Rect(rect)
        mouse_position = self.mouse_on_picture(pygame.mouse.get_pos())
        hovered = action is not None and rect.collidepoint(mouse_position)
        color = UI_COLORS["Button Hover"] if hovered else UI_COLORS["Button"]
        if action is None:
            color = UI_COLORS["Disabled Button"]
        pygame.draw.rect(self.screen, color, rect, border_radius=9)
        self.text(label, rect.centerx, rect.centery - size // 3, size,
                  CREAM if action else UI_COLORS["Disabled Text"], center=True)
        if action:
            self.buttons.append((rect, action))

    def header(self, title, subtitle):
        self.text(title, 400, 30, 42, center=True)
        self.text(subtitle, 400, 79, 24, GOLD, center=True)

    def draw_menu(self):
        self.text(GAME_TITLE, 400, 53, 58, center=True)
        self.text(f"Playing as {self.player_name}", 400, 110, 24, GOLD, center=True)
        draw_bear(self.screen, (400, 163), self.saved["equipped_accessory"])
        self.button("Players", (39, 225, 185, 49), lambda: self.show("players"))
        self.button("Leaderboard", (576, 225, 185, 49), lambda: self.show("leaderboard"))
        self.button("World map", (260, 225, 280, 49), lambda: self.show("map"))
        self.button("Berry shop", (260, 284, 280, 49), lambda: self.show("shop"))
        self.button("Achievements", (260, 343, 280, 49), lambda: self.show("achievements"))
        for x, key, label in ((215, "music", "Music"), (405, "sound", "Effects")):
            if self.audio.channel is None:
                self.button(f"{label} unavailable", (x, 413, 180, 43))
            else:
                status = "On" if self.saved[key] else "Off"
                self.button(f"{label} {status}", (x, 413, 180, 43),
                            lambda key=key: self.toggle_audio(key))
        self.text("Move with the arrow keys or WASD. Collect berries before time runs out.",
                  400, 480, 24, center=True)
        for index, (name, _, points, _) in enumerate(BERRIES):
            x = 70 + index * 132
            draw_berry(self.screen, (x, 533), index)
            self.text(name, x, 553, 20, center=True)
            points_color = UI_COLORS["Warning"] if points < 0 else GOLD
            self.text(f"{points:+}", x, 576, 20, points_color, center=True)

    def draw_player_pages(self, attribute):
        page = getattr(self, attribute)
        self.button("Previous", (40, 548, 130, 43),
                    (lambda: self.page_players(attribute, -1)) if page > 0 else None)
        self.button("Next", (181, 548, 130, 43),
                    (lambda: self.page_players(attribute, 1))
                    if (page + 1) * 5 < len(self.profiles) else None)
        self.button("Main menu", (610, 548, 150, 43), lambda: self.show("menu"))

    def draw_players(self):
        self.header("Players", f"Playing as {self.player_name}")
        offset = self.player_page * 5
        for index, name in enumerate(list(self.profiles)[offset:offset + 5]):
            label = f"{name} (active)" if name == self.player_name else name
            y = 135 + index * 66
            self.button(label, (108, y, 465, 53),
                        lambda name=name: self.switch_player(name))
            delete_action = None
            if self.saving and len(self.profiles) > 1:
                delete_action = lambda name=name: self.confirm_delete_player(name)
            self.button("Delete", (585, y, 107, 53), delete_action)
        if len(self.profiles) == 1:
            self.text("Create another player before deleting the only profile.",
                      400, 483, 20, center=True)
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
            y = 165 + index * 66
            player = self.profiles[name]
            color = GOLD if name == self.player_name else CREAM
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40, y, 720, 54), border_radius=10)
            self.text(f"{offset + index + 1}. {name}", 55, y + 15, 24, color)
            self.text(f"{player['high_score']:,}", 435, y + 15, 24, color)
            self.text(f"{len(player['completed_levels'])} / {len(LEVELS)}", 616, y + 15, 24, color)
        self.draw_player_pages("board_page")

    def turn_page(self, direction):
        self.page = max(0, min(len(REGIONS) - 1, self.page + direction))

    def draw_map(self):
        name, ground, trees, _ = REGIONS[self.page]
        self.header(name, f"Region {self.page + 1} of {len(REGIONS)}   |   {self.saved['coins']} coins")
        pygame.draw.rect(self.screen, trees, (30, 126, 740, 408), border_radius=24)
        # These coordinates place the four clickable markers on each regional map.
        positions = [(87, 432), (215, 349), (100, 260), (242, 174)]
        pygame.draw.lines(self.screen, ground, False, positions, 14)
        for index, (x, y) in enumerate(positions):
            level = self.page * 4 + index + 1
            name, target, seconds = LEVELS[level - 1]
            unlocked = level <= self.saved["unlocked_level"]
            completed = level in self.saved["completed_levels"]
            self.button(str(level), (x - 23, y - 23, 46, 46),
                        (lambda level=level: self.start_level(level)) if unlocked else None, 30)
            best = self.saved["best_scores"].get(str(level), 0)
            status = f"Replay  |  Best {best:,}" if completed else ("Play" if unlocked else "Locked")
            detail = f"{target:,} points / {seconds}s   |   {status}"
            rect = (x + 42, y - 25, 370, 50)
            self.button(name, rect, (lambda level=level: self.start_level(level)) if unlocked else None)
            self.text(detail, x + 48, y + 29, 20)
        self.button("Previous", (30, 551, 130, 43),
                    (lambda: self.turn_page(-1)) if self.page > 0 else None)
        self.button("Next region", (170, 551, 130, 43),
                    (lambda: self.turn_page(1)) if self.page < len(REGIONS) - 1 else None)
        self.button("Shop", (469, 551, 145, 43), lambda: self.show("shop"))
        self.button("Main menu", (625, 551, 145, 43), lambda: self.show("menu"))

    def draw_shop(self):
        self.header("Berry Shop", f"{self.saved['coins']:,} Berry Coins")
        self.button("Abilities 1–4", (40, 119, 230, 42), lambda: self.select_shop_page(0))
        self.button("Abilities 5–8", (285, 119, 230, 42), lambda: self.select_shop_page(1))
        self.button("Accessories", (530, 119, 230, 42), lambda: self.select_shop_page(2))
        accessory = self.shop_page == 2
        items = ACCESSORIES if accessory else UPGRADES[self.shop_page * 4:self.shop_page * 4 + 4]
        owned = self.saved["accessories" if accessory else "upgrades"]
        for index, item in enumerate(items):
            name, price, required, description = item
            y = 181 + index * 82
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40, y, 720, 72), border_radius=10)
            self.text(name, 57, y + 10, 30)
            self.text(description, 57, y + 43, 20)
            action = None
            if name in owned:
                label = "Owned"
                if accessory:
                    label = "Remove" if self.saved["equipped_accessory"] == name else "Equip"
                    action = lambda item=item: self.buy_or_equip(item, True)
            elif required > self.saved["unlocked_level"]:
                label = f"Level {required}  |  {price} coins"
            else:
                label = f"Buy for {price} coins"
                if self.saved["coins"] >= price:
                    action = lambda item=item: self.buy_or_equip(item, accessory)
            self.button(label, (520, y + 15, 221, 42), action, 20)
        if not accessory:
            self.text("Your strongest basket and fastest paws apply automatically.",
                      40, 520, 20, GOLD)
        if self.shop_return == "result":
            self.button("Back to results", (40, 552, 170, 43), lambda: self.show("result"))
        else:
            self.button("World map", (40, 552, 150, 43), lambda: self.show("map"))
        self.button("Main menu", (610, 552, 150, 43), lambda: self.show("menu"))
        draw_bear(self.screen, (400, 571), self.saved["equipped_accessory"])

    def select_shop_page(self, page):
        self.shop_page = page
        self.buttons.clear()

    def draw_achievements(self):
        self.header("Achievements", f"{len(self.saved['achievements'])} of 5 earned")
        for index, region in enumerate(REGIONS, 1):
            y = 127 + (index - 1) * 82
            earned = region[3] in self.saved["achievements"]
            pygame.draw.rect(self.screen, UI_COLORS["Panel"], (40, y, 720, 70), border_radius=10)
            self.text(region[3], 57, y + 8, 30, GOLD if earned else CREAM)
            status = "Earned" if earned else f"Complete level {index * 4}"
            self.text(status, 57, y + 40, 20)
        self.button("Main menu", (610, 552, 150, 43), lambda: self.show("menu"))

    def draw_play(self):
        self.screen.blit(self.scene, (0, 0))
        self.draw_weather()
        for position, kind in self.berries:
            draw_berry(self.screen, position, kind)
        draw_bear(self.screen, self.position, self.saved["equipped_accessory"])
        for position, value, age in self.messages:
            points_color = UI_COLORS["Warning"] if value < 0 else GOLD
            self.text(f"{value:+}", position.x, position.y - 30 - age * 38,
                      24, points_color, center=True)
        self.text(f"{self.level}. {LEVELS[self.level - 1][0]}", 22, 13, 30)
        self.text(f"{self.score:,} / {self.target:,} points", 22, 50)
        self.text(f"+{self.round_coins} coins", 299, 50, 24, GOLD)
        self.text(f"{math.ceil(self.remaining)}s", 575, 45, 42,
                  UI_COLORS["Warning"] if self.remaining <= 10 else CREAM)
        self.button("World map", (670, 24, 110, 40), lambda: self.finish(False, True), 20)
        pygame.draw.rect(self.screen, UI_COLORS["Progress Track"], (22, 83, 756, 9), border_radius=4)
        width = int(756 * min(1, self.score / self.target))
        pygame.draw.rect(self.screen, GOLD, (22, 83, width, 9), border_radius=4)

    def draw_result(self):
        title = "Adventure complete!" if self.level == len(LEVELS) and self.won else (
            "Level complete!" if self.won else "Time's up!"
        )
        self.header(title, LEVELS[self.level - 1][0])
        draw_bear(self.screen, (400, 174), self.saved["equipped_accessory"])
        self.text(f"{self.score:,} points   |   +{self.round_coins} coins",
                  400, 234, 42, center=True)
        self.text(f"Level best {self.saved['best_scores'][str(self.level)]:,}"
                  f"   |   Personal best {self.saved['high_score']:,}",
                  400, 288, 24, center=True)
        self.text(f"Session total {self.session_score:,}", 400, 320, 24, center=True)
        if self.achievement:
            self.text(f"Achievement earned  •  {self.achievement}",
                      400, 366, 30, GOLD, center=True)
        if self.won and self.level < len(LEVELS):
            self.button("Next level", (260, 416, 280, 46),
                        lambda: self.start_level(self.level + 1))
        self.button("Replay level", (260, 475, 280, 46), lambda: self.start_level(self.level))
        self.button("Shop", (260, 534, 135, 46), lambda: self.show("shop"))
        self.button("World map", (405, 534, 135, 46), lambda: self.show("map"))

    def draw(self):
        self.screen.fill(UI_COLORS["Background"])
        self.buttons.clear()
        screens = {
            "menu": self.draw_menu, "map": self.draw_map, "shop": self.draw_shop,
            "achievements": self.draw_achievements, "play": self.draw_play,
            "result": self.draw_result, "players": self.draw_players,
            "new_player": self.draw_new_player, "delete_player": self.draw_delete_player,
            "leaderboard": self.draw_leaderboard,
        }
        screens[self.state]()
        if self.warning and self.state != "play":
            self.text(self.warning, 400, 612, 20, GOLD, center=True)
        window = pygame.display.get_surface()
        picture = self.picture_rect()
        window.fill(UI_COLORS["Background"])
        if picture.size == self.screen.get_size():
            window.blit(self.screen, picture)
        else:
            scaled_screen = pygame.transform.smoothscale(self.screen, picture.size)
            window.blit(scaled_screen, picture)
        pygame.display.flip()

    # KEYBOARD AND MOUSE INPUT
    # Menu clicks and the hidden teleport are handled here. Held movement keys are read in update_play.
    def handle_event(self, event):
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
            if event.key == pygame.K_ESCAPE:
                if self.state == "play":
                    self.finish(False, True)
                elif self.state == "result":
                    self.show("map")
                elif self.state == "shop" and self.shop_return == "result":
                    self.show("result")
                elif self.state in ("new_player", "delete_player"):
                    self.show("players")
                elif self.state == "menu":
                    self.running = False
                else:
                    self.show("menu")
            elif event.key == pygame.K_x and self.state == "play":
                # The secret X key jumps to a random berry when one is available.
                fresh_positions = [position for position, kind in self.berries if kind != SPOILED_BERRY]
                destination = random.choice(fresh_positions) if fresh_positions else FIELD.center
                self.position = pygame.Vector2(destination)
                self.keep_bear_in_field()
            elif self.state == "new_player":
                if event.key == pygame.K_BACKSPACE:
                    self.new_name = self.new_name[:-1]
                    self.name_error = ""
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    self.create_player()

    def run(self):
        self.draw()
        while self.running:
            elapsed = self.clock.tick(60) / 1000
            self.animation_time += elapsed
            was_playing = self.state == "play"
            for event in pygame.event.get():
                self.handle_event(event)
                if not self.running:
                    break
            if self.running:
                if was_playing and self.state == "play":
                    self.update_play(elapsed, min(elapsed, 0.05))
                self.draw()


# STARTUP
# Pygame starts here when you run this file directly.
def main():
    # Allow the device to choose its sample rate and speaker count.
    audio_changes = pygame.AUDIO_ALLOW_FREQUENCY_CHANGE | pygame.AUDIO_ALLOW_CHANNELS_CHANGE
    pygame.mixer.pre_init(44100, -16, 2, 512, allowedchanges=audio_changes)
    pygame.init()
    try:
        Game().run()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
