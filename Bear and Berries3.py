"""
Script: bears_berry_adventure.py
Action: Play a five-level woodland berry collection game.
Author: Erin Mahoney
"""

import pygame
import sys
import random
import time
import math
from array import array

# =======================================
# INITIALIZE PYGAME
# =======================================

pygame.mixer.pre_init(44100, -16, 1, 512)
pygame.init()

clock = pygame.time.Clock()

# Window settings.
WIDTH = 600
HEIGHT = 750
HUD_HEIGHT = 140
FPS = 40

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bear's Berry Adventure")

# =======================================
# COLORS AND FONTS
# =======================================

WHITE = (255, 255, 255)
BLACK = (30, 25, 20)

GREEN = (114, 166, 46)
BLUE = (64, 94, 172)
YELLOW = (230, 190, 40)
ORANGE = (231, 134, 44)
PURPLE = (133, 70, 172)
RED = (255, 60, 60)

GRASS = (183, 217, 155)
FOREST = (41, 62, 48)
LEAF = (55, 125, 57)
PANEL = (53, 79, 60)

BROWN = (169, 112, 70)
DARKBROWN = (119, 71, 39)
LIGHTBROWN = (233, 196, 157)
GOLD = (255, 215, 100)

font = pygame.font.Font(None, 28)
smallFont = pygame.font.Font(None, 23)
titleFont = pygame.font.Font(None, 38)
largeFont = pygame.font.Font(None, 50)

# =======================================
# GAME SETTINGS
# =======================================

MOVE_SPEED = 6
FOOD_SIZE = 26
NEW_FOOD = 40

FOOD_TYPES = [
    {
        'name': 'Gooseberry',
        'color': GREEN,
        'points': 10,
        'chance': 45
    },
    {
        'name': 'Blueberry',
        'color': BLUE,
        'points': 25,
        'chance': 25
    },
    {
        'name': 'Golden Berry',
        'color': YELLOW,
        'points': 50,
        'chance': 15
    },
    {
        'name': 'Cloudberry',
        'color': ORANGE,
        'points': 75,
        'chance': 10
    },
    {
        'name': 'Blackberry',
        'color': PURPLE,
        'points': 100,
        'chance': 5
    }
]

# =======================================
# LEVEL CONFIGURATION
# =======================================

LEVELS = [
    {
        'name': 'Sunny Meadow',
        'target': 500,
        'time': 60,
        'background': (183, 217, 155),
        'grass': (168, 206, 140),
        'trees': (55, 125, 57),
        'trunk': (119, 71, 39)
    },
    {
        'name': 'Birch Woodland',
        'target': 750,
        'time': 55,
        'background': (155, 190, 130),
        'grass': (138, 175, 115),
        'trees': (75, 140, 75),
        'trunk': (225, 220, 205)
    },
    {
        'name': 'Pine Forest',
        'target': 1000,
        'time': 50,
        'background': (100, 150, 110),
        'grass': (85, 130, 95),
        'trees': (30, 90, 65),
        'trunk': (100, 65, 40)
    },
    {
        'name': 'Enchanted Woods',
        'target': 1250,
        'time': 45,
        'background': (155, 140, 190),
        'grass': (135, 120, 170),
        'trees': (95, 65, 140),
        'trunk': (90, 65, 105)
    },
    {
        'name': 'Mystic Forest',
        'target': 1500,
        'time': 40,
        'background': (65, 85, 125),
        'grass': (55, 70, 105),
        'trees': (40, 55, 95),
        'trunk': (75, 55, 90)
    }
]

# =======================================
# GAME VARIABLES
# =======================================

currentLevel = 0
highestLevel = 1

levelScore = 0
totalScore = 0
highScore = 0

foodCollected = 0
foodCounter = 0

timeLeft = LEVELS[0]['time']
startTime = 0

gameState = 'menu'

musicEnabled = True
soundsEnabled = True

audioAvailable = pygame.mixer.get_init() is not None

backgroundMusic = None
musicChannel = None
soundEffects = {}

foods = []
pointMessages = []

playArea = pygame.Rect(
    0, HUD_HEIGHT, WIDTH, HEIGHT - HUD_HEIGHT
)

player = pygame.Rect(275, 400, 50, 50)

# =======================================
# WOODLAND DECORATIONS
# =======================================

trees = [
    (20, 185),
    (580, 220),
    (20, 400),
    (580, 470),
    (25, 690),
    (575, 690)
]

flowers = []
grassPatches = []
fireflies = []

for i in range(35):
    flowers.append((
        random.randint(20, WIDTH - 20),
        random.randint(HUD_HEIGHT + 20, HEIGHT - 20)
    ))

for i in range(25):
    grassPatches.append((
        random.randint(0, WIDTH),
        random.randint(HUD_HEIGHT, HEIGHT)
    ))

for i in range(30):
    fireflies.append((
        random.randint(20, WIDTH - 20),
        random.randint(HUD_HEIGHT + 20, HEIGHT - 20)
    ))

# =======================================
# MUSIC AND SOUND EFFECTS
# =======================================

def createMelody(notes, volume=0.15):
    """Generate an original sound or melody."""

    if not audioAvailable:
        return None

    sampleRate, audioFormat, channels = pygame.mixer.get_init()

    samples = array('h')

    for frequency, duration in notes:

        totalSamples = int(sampleRate * duration)

        for i in range(totalSamples):

            if frequency == 0:
                value = 0

            else:
                fadeIn = min(
                    1, i / (sampleRate * 0.02)
                )

                fadeOut = min(
                    1,
                    (totalSamples - i) /
                    (sampleRate * 0.05)
                )

                envelope = fadeIn * fadeOut

                wave = (
                    math.sin(
                        2 * math.pi * frequency *
                        i / sampleRate
                    )
                    + 0.2 * math.sin(
                        4 * math.pi * frequency *
                        i / sampleRate
                    )
                )

                value = int(
                    24000 * volume * envelope * wave
                )

                value = max(-32768, min(32767, value))

            for channel in range(channels):
                samples.append(value)

    return pygame.mixer.Sound(buffer=samples.tobytes())


def setupAudio():
    """Prepare background music and sound effects."""

    global backgroundMusic, musicChannel

    if not audioAvailable:
        print('Audio unavailable. Continuing without sound.')
        return

    pygame.mixer.set_num_channels(16)
    pygame.mixer.set_reserved(1)

    # Original cozy woodland melody.
    backgroundMusic = createMelody([
        (261.63, 0.50),
        (329.63, 0.50),
        (392.00, 0.50),
        (440.00, 0.50),
        (392.00, 0.50),
        (329.63, 0.50),
        (293.66, 0.50),
        (261.63, 0.75),
        (0, 0.25),
        (293.66, 0.50),
        (349.23, 0.50),
        (440.00, 0.50),
        (523.25, 0.50),
        (440.00, 0.50),
        (392.00, 0.50),
        (329.63, 0.50),
        (261.63, 1.00),
        (0, 0.50)
    ], 0.10)

    musicChannel = pygame.mixer.Channel(0)

    # Individual berry sounds.
    soundEffects[10] = createMelody([
        (523.25, 0.10)
    ], 0.20)

    soundEffects[25] = createMelody([
        (523.25, 0.08),
        (659.25, 0.12)
    ], 0.20)

    soundEffects[50] = createMelody([
        (659.25, 0.08),
        (783.99, 0.15)
    ], 0.20)

    soundEffects[75] = createMelody([
        (523.25, 0.08),
        (659.25, 0.08),
        (880.00, 0.18)
    ], 0.22)

    soundEffects[100] = createMelody([
        (523.25, 0.08),
        (659.25, 0.08),
        (783.99, 0.08),
        (1046.50, 0.25)
    ], 0.25)

    # Menu button.
    soundEffects['click'] = createMelody([
        (440.00, 0.08)
    ], 0.15)

    # Countdown warning.
    soundEffects['countdown'] = createMelody([
        (440.00, 0.12)
    ], 0.12)

    # Level complete.
    soundEffects['levelup'] = createMelody([
        (523.25, 0.15),
        (659.25, 0.15),
        (783.99, 0.15),
        (1046.50, 0.40)
    ], 0.25)

    # Game over.
    soundEffects['gameover'] = createMelody([
        (392.00, 0.25),
        (329.63, 0.25),
        (293.66, 0.25),
        (261.63, 0.60)
    ], 0.20)

    # Adventure completed.
    soundEffects['victory'] = createMelody([
        (523.25, 0.20),
        (659.25, 0.20),
        (783.99, 0.20),
        (1046.50, 0.30),
        (783.99, 0.20),
        (1046.50, 0.70)
    ], 0.25)


def playSound(soundName):
    """Play a sound effect."""

    if audioAvailable and soundsEnabled:

        if soundName in soundEffects:
            soundEffects[soundName].play()


def startMusic():
    """Play background music continuously."""

    if audioAvailable and musicEnabled:

        if not musicChannel.get_busy():
            musicChannel.play(backgroundMusic, loops=-1)


def toggleMusic():
    """Turn background music on or off."""

    global musicEnabled

    musicEnabled = not musicEnabled

    if audioAvailable:

        if musicEnabled:
            startMusic()

        else:
            musicChannel.stop()


def toggleSounds():
    """Turn sound effects on or off."""

    global soundsEnabled

    soundsEnabled = not soundsEnabled


# =======================================
# TEXT FUNCTIONS
# =======================================

def drawText(text, textFont, color, x, y):
    """Display text at a specific location."""

    textSurface = textFont.render(text, True, color)

    screen.blit(textSurface, (x, y))


def drawCenteredText(text, textFont, color, y):
    """Display centered text."""

    textSurface = textFont.render(text, True, color)

    textRect = textSurface.get_rect(
        center=(WIDTH // 2, y)
    )

    screen.blit(textSurface, textRect)


def drawButton(rect, text):
    """Draw a button with a hover effect."""

    if rect.collidepoint(pygame.mouse.get_pos()):
        buttonColor = LIGHTBROWN
    else:
        buttonColor = GRASS

    pygame.draw.rect(
        screen, buttonColor,
        rect, border_radius=12
    )

    textSurface = font.render(text, True, FOREST)

    screen.blit(
        textSurface,
        textSurface.get_rect(center=rect.center)
    )


# =======================================
# WOODLAND BACKGROUND
# =======================================

def drawForest():
    """Draw the current level's woodland environment."""

    level = LEVELS[currentLevel]

    screen.fill(level['background'])

    # Grass patches.
    for x, y in grassPatches:

        pygame.draw.ellipse(
            screen,
            level['grass'],
            (x - 35, y - 20, 70, 40)
        )

    # Woodland flowers.
    for x, y in flowers:

        pygame.draw.line(
            screen, LEAF,
            (x, y), (x, y + 8), 2
        )

        pygame.draw.circle(
            screen, WHITE, (x - 3, y), 3
        )

        pygame.draw.circle(
            screen, WHITE, (x + 3, y), 3
        )

        pygame.draw.circle(
            screen, WHITE, (x, y - 3), 3
        )

        pygame.draw.circle(
            screen, YELLOW, (x, y), 2
        )

    # Woodland trees.
    for x, y in trees:

        pygame.draw.rect(
            screen,
            level['trunk'],
            (x - 6, y, 12, 35)
        )

        # Pine trees in level three.
        if currentLevel == 2:

            pygame.draw.polygon(
                screen,
                level['trees'],
                [
                    (x, y - 50),
                    (x - 28, y + 10),
                    (x + 28, y + 10)
                ]
            )

            pygame.draw.polygon(
                screen,
                (45, 110, 75),
                [
                    (x, y - 35),
                    (x - 23, y + 20),
                    (x + 23, y + 20)
                ]
            )

        else:

            pygame.draw.circle(
                screen,
                level['trees'],
                (x, y - 8),
                28
            )

            pygame.draw.circle(
                screen,
                level['trees'],
                (x - 10, y - 20),
                19
            )

        # Birch tree markings.
        if currentLevel == 1:

            for offset in [5, 15, 25]:

                pygame.draw.line(
                    screen, BLACK,
                    (x - 6, y + offset),
                    (x + 1, y + offset), 2
                )

    # Magical mushrooms in level four.
    if currentLevel == 3:

        for x, y in flowers[::3]:

            pygame.draw.rect(
                screen, LIGHTBROWN,
                (x - 3, y, 6, 12)
            )

            pygame.draw.ellipse(
                screen, PURPLE,
                (x - 10, y - 7, 20, 12)
            )

            pygame.draw.circle(
                screen, WHITE, (x - 3, y - 3), 2
            )

    # Glowing fireflies in level five.
    if currentLevel == 4:

        for x, y in fireflies:

            glow = int(
                170 + 70 *
                math.sin(time.monotonic() * 3 + x)
            )

            pygame.draw.circle(
                screen,
                (glow, glow, 100),
                (x, y), 3
            )


# =======================================
# BEAR CHARACTER
# =======================================

def drawBear(x, y):
    """Draw the little bear character."""

    # Shadow.
    pygame.draw.ellipse(
        screen, (100, 110, 85),
        (x + 3, y + 43, 44, 8)
    )

    # Body.
    pygame.draw.ellipse(
        screen, BROWN,
        (x + 7, y + 20, 36, 30)
    )

    # Stomach.
    pygame.draw.ellipse(
        screen, LIGHTBROWN,
        (x + 15, y + 26, 20, 21)
    )

    # Feet.
    pygame.draw.ellipse(
        screen, DARKBROWN,
        (x + 5, y + 40, 16, 10)
    )

    pygame.draw.ellipse(
        screen, DARKBROWN,
        (x + 29, y + 40, 16, 10)
    )

    # Arms.
    pygame.draw.ellipse(
        screen, BROWN,
        (x + 2, y + 26, 12, 18)
    )

    pygame.draw.ellipse(
        screen, BROWN,
        (x + 36, y + 26, 12, 18)
    )

    # Ears.
    pygame.draw.circle(
        screen, DARKBROWN,
        (x + 9, y + 8), 9
    )

    pygame.draw.circle(
        screen, DARKBROWN,
        (x + 41, y + 8), 9
    )

    # Inside of ears.
    pygame.draw.circle(
        screen, LIGHTBROWN,
        (x + 9, y + 8), 5
    )

    pygame.draw.circle(
        screen, LIGHTBROWN,
        (x + 41, y + 8), 5
    )

    # Head.
    pygame.draw.circle(
        screen, BROWN,
        (x + 25, y + 20), 21
    )

    # Muzzle.
    pygame.draw.ellipse(
        screen, LIGHTBROWN,
        (x + 13, y + 23, 24, 15)
    )

    # Eyes.
    pygame.draw.circle(
        screen, BLACK,
        (x + 16, y + 17), 3
    )

    pygame.draw.circle(
        screen, BLACK,
        (x + 34, y + 17), 3
    )

    # Eye highlights.
    pygame.draw.circle(
        screen, WHITE,
        (x + 15, y + 16), 1
    )

    pygame.draw.circle(
        screen, WHITE,
        (x + 33, y + 16), 1
    )

    # Nose.
    pygame.draw.ellipse(
        screen, BLACK,
        (x + 21, y + 25, 8, 5)
    )

    # Smile.
    pygame.draw.arc(
        screen, DARKBROWN,
        (x + 18, y + 27, 14, 8),
        math.pi, 2 * math.pi, 2
    )

    # Rosy cheeks.
    pygame.draw.circle(
        screen, (210, 140, 120),
        (x + 10, y + 25), 3
    )

    pygame.draw.circle(
        screen, (210, 140, 120),
        (x + 40, y + 25), 3
    )


# =======================================
# BERRY FUNCTIONS
# =======================================

def createFood():
    """Generate a random berry."""

    foodType = random.choices(
        FOOD_TYPES,
        weights=[
            berry['chance'] for berry in FOOD_TYPES
        ],
        k=1
    )[0]

    foodRect = pygame.Rect(
        random.randint(0, WIDTH - FOOD_SIZE),
        random.randint(
            HUD_HEIGHT, HEIGHT - FOOD_SIZE
        ),
        FOOD_SIZE,
        FOOD_SIZE
    )

    return {
        'name': foodType['name'],
        'rect': foodRect,
        'color': foodType['color'],
        'points': foodType['points']
    }


def drawBerry(food):
    """Draw a cluster of berries."""

    x, y = food['rect'].center
    color = food['color']

    # Shadow.
    pygame.draw.ellipse(
        screen, (105, 125, 85),
        (x - 12, y + 8, 24, 6)
    )

    # Berry cluster.
    pygame.draw.circle(
        screen, color, (x - 6, y - 3), 7
    )

    pygame.draw.circle(
        screen, color, (x + 6, y - 3), 7
    )

    pygame.draw.circle(
        screen, color, (x, y + 5), 7
    )

    # Leaves.
    pygame.draw.ellipse(
        screen, LEAF,
        (x - 10, y - 13, 10, 6)
    )

    pygame.draw.ellipse(
        screen, LEAF,
        (x + 1, y - 13, 10, 6)
    )

    # Highlights.
    pygame.draw.circle(
        screen, WHITE, (x - 8, y - 5), 2
    )

    pygame.draw.circle(
        screen, WHITE, (x + 4, y - 5), 2
    )

    pygame.draw.circle(
        screen, WHITE, (x - 2, y + 3), 2
    )

    # Special sparkle for purple berries.
    if food['points'] == 100:

        pygame.draw.line(
            screen, GOLD,
            (x + 10, y - 12),
            (x + 18, y - 12), 2
        )

        pygame.draw.line(
            screen, GOLD,
            (x + 14, y - 16),
            (x + 14, y - 8), 2
        )


# =======================================
# SCOREBOARD
# =======================================

def drawScoreboard():
    """Display the level, score and countdown."""

    level = LEVELS[currentLevel]

    pygame.draw.rect(
        screen, FOREST,
        (0, 0, WIDTH, HUD_HEIGHT)
    )

    drawCenteredText(
        "Bear's Berry Adventure",
        titleFont, LIGHTBROWN, 20
    )

    drawCenteredText(
        'Level ' + str(currentLevel + 1)
        + ' - ' + level['name'],
        font, GRASS, 49
    )

    drawText(
        'Level: ' + str(levelScore)
        + ' / ' + str(level['target']),
        font, WHITE, 15, 70
    )

    drawText(
        'Total: ' + str(totalScore),
        font, WHITE, 15, 96
    )

    drawText(
        'High: ' + str(highScore),
        font, GOLD, 360, 96
    )

    # Change timer color when time is low.
    if timeLeft <= 10:
        timerColor = RED
    else:
        timerColor = WHITE

    drawText(
        'Time: ' + str(timeLeft) + 's',
        font, timerColor, 360, 70
    )

    # Level progress bar.
    progress = min(
        1, levelScore / level['target']
    )

    barWidth = int(progress * WIDTH)

    pygame.draw.rect(
        screen, BLACK,
        (0, 125, WIDTH, 15)
    )

    pygame.draw.rect(
        screen, GRASS,
        (0, 125, barWidth, 15)
    )


def drawPointMessages():
    """Display floating point notifications."""

    for message in pointMessages[:]:

        text = '+' + str(message['points'])

        drawText(
            text, font, BLACK,
            message['x'] + 1,
            message['y'] + 1
        )

        drawText(
            text, font,
            message['color'],
            message['x'],
            message['y']
        )

        message['y'] -= 1
        message['life'] -= 1

        if message['life'] <= 0:
            pointMessages.remove(message)


# =======================================
# LEVEL AND GAME MANAGEMENT
# =======================================

def startLevel():
    """Start the current level with a fresh timer."""

    global levelScore, foodCounter
    global timeLeft, startTime, gameState
    global highestLevel

    levelScore = 0
    foodCounter = 0

    timeLeft = LEVELS[currentLevel]['time']

    player.center = playArea.center

    foods.clear()
    pointMessages.clear()

    # Generate starting berries.
    for i in range(25):
        foods.append(createFood())

    # Record the highest level reached.
    highestLevel = max(
        highestLevel, currentLevel + 1
    )

    startTime = time.monotonic()
    gameState = 'playing'


def startAdventure():
    """Start a new adventure from level one."""

    global currentLevel, totalScore
    global foodCollected

    currentLevel = 0
    totalScore = 0
    foodCollected = 0

    startLevel()


def nextLevel():
    """Advance to the next woodland level."""

    global currentLevel

    if currentLevel < len(LEVELS) - 1:

        currentLevel += 1
        startLevel()


def quitGame():
    """Display results and close the game."""

    print()
    print("BEAR'S BERRY ADVENTURE")
    print('----------------------------')
    print('Total Score:', totalScore)
    print('High Score:', highScore)
    print('Highest Level Reached:', highestLevel)
    print('Berries Collected:', foodCollected)
    print('----------------------------')
    print('Thanks for playing!')

    pygame.quit()
    sys.exit()


# =======================================
# MAIN MENU
# =======================================

playButton = pygame.Rect(125, 155, 350, 48)


def drawMenu():
    """Display the main menu."""

    drawForest()

    pygame.draw.rect(
        screen, FOREST,
        (35, 10, WIDTH - 70, HEIGHT - 20),
        border_radius=20
    )

    drawBear(WIDTH // 2 - 25, 20)

    drawCenteredText(
        "Bear's Berry Adventure",
        titleFont, LIGHTBROWN, 95
    )

    drawCenteredText(
        'A cozy woodland adventure',
        font, GRASS, 125
    )

    drawButton(playButton, 'PLAY ADVENTURE')

    drawCenteredText(
        'Highest Level Reached: '
        + str(highestLevel) + ' / 5',
        smallFont, GOLD, 220
    )

    # Instructions panel.
    pygame.draw.rect(
        screen, PANEL,
        (55, 245, WIDTH - 110, 150),
        border_radius=12
    )

    drawCenteredText(
        'HOW TO PLAY',
        titleFont, LIGHTBROWN, 265
    )

    instructions = [
        'Collect berries to reach each level goal.',
        'Reach the target before time runs out!',
        'Complete all five woodland levels.',
        'WASD or Arrow Keys - Move',
        'R - Restart Adventure',
        'M - Main Menu    ESC - Quit'
    ]

    y = 290

    for instruction in instructions:

        drawCenteredText(
            instruction,
            smallFont, WHITE, y
        )

        y += 18

    # Berry guide panel.
    pygame.draw.rect(
        screen, PANEL,
        (55, 410, WIDTH - 110, 210),
        border_radius=12
    )

    drawCenteredText(
        'BERRY GUIDE',
        titleFont, LIGHTBROWN, 430
    )

    y = 450

    for berry in FOOD_TYPES:

        sampleBerry = {
            'rect': pygame.Rect(80, y, 26, 26),
            'color': berry['color'],
            'points': berry['points']
        }

        drawBerry(sampleBerry)

        drawText(
            berry['name'],
            font, WHITE, 125, y + 3
        )

        pointColor = LIGHTBROWN

        if berry['points'] == 100:
            pointColor = (215, 165, 255)

        drawText(
            str(berry['points']) + ' pts',
            font, pointColor, 415, y + 3
        )

        y += 32

    # Audio controls.
    musicStatus = 'ON' if musicEnabled else 'OFF'
    soundStatus = 'ON' if soundsEnabled else 'OFF'

    if not audioAvailable:
        musicStatus = 'Unavailable'
        soundStatus = 'Unavailable'

    drawCenteredText(
        'B - Music: ' + musicStatus,
        smallFont, GRASS, 650
    )

    drawCenteredText(
        'V - Sound Effects: ' + soundStatus,
        smallFont, GRASS, 675
    )

    drawCenteredText(
        'ENTER - Play    ESC - Quit',
        smallFont, LIGHTBROWN, 715
    )


# =======================================
# LEVEL COMPLETE SCREEN
# =======================================

nextButton = pygame.Rect(150, 465, 300, 50)


def drawLevelComplete():
    """Display the completed level results."""

    screen.fill(FOREST)

    drawBear(WIDTH // 2 - 25, 65)

    drawCenteredText(
        'LEVEL COMPLETE!',
        largeFont, GOLD, 155
    )

    drawCenteredText(
        LEVELS[currentLevel]['name'],
        titleFont, LIGHTBROWN, 205
    )

    drawCenteredText(
        'Great job, little bear!',
        font, WHITE, 245
    )

    drawCenteredText(
        'Level Score: ' + str(levelScore),
        font, WHITE, 300
    )

    drawCenteredText(
        'Total Score: ' + str(totalScore),
        font, GOLD, 335
    )

    drawCenteredText(
        'Time Remaining: ' + str(timeLeft) + 's',
        font, WHITE, 370
    )

    upcomingLevel = LEVELS[currentLevel + 1]

    drawCenteredText(
        'Next: ' + upcomingLevel['name'],
        titleFont, GRASS, 425
    )

    drawButton(nextButton, 'CONTINUE ADVENTURE')

    drawCenteredText(
        'Press ENTER for the next level',
        smallFont, WHITE, 550
    )

    drawCenteredText(
        'Press M for main menu',
        smallFont, WHITE, 580
    )


# =======================================
# GAME OVER SCREEN
# =======================================

restartButton = pygame.Rect(150, 465, 300, 50)


def drawGameOver():
    """Display results when time runs out."""

    screen.fill(FOREST)

    drawBear(WIDTH // 2 - 25, 65)

    drawCenteredText(
        'TIME IS UP!',
        largeFont, LIGHTBROWN, 155
    )

    drawCenteredText(
        'Nice try, little bear!',
        titleFont, WHITE, 210
    )

    drawCenteredText(
        'Level Reached: ' + str(currentLevel + 1),
        font, WHITE, 270
    )

    drawCenteredText(
        'Total Score: ' + str(totalScore),
        titleFont, GOLD, 310
    )

    drawCenteredText(
        'High Score: ' + str(highScore),
        font, WHITE, 350
    )

    drawCenteredText(
        'Berries Collected: ' + str(foodCollected),
        font, WHITE, 390
    )

    drawButton(restartButton, 'PLAY AGAIN')

    drawCenteredText(
        'Press R to restart adventure',
        font, GRASS, 550
    )

    drawCenteredText(
        'Press M for main menu',
        font, WHITE, 585
    )

    drawCenteredText(
        'Press ESC to quit',
        font, WHITE, 620
    )


# =======================================
# VICTORY SCREEN
# =======================================

def drawVictory():
    """Celebrate completing every woodland level."""

    screen.fill(FOREST)

    # Decorative victory sparkles.
    for x, y in fireflies:

        pygame.draw.circle(
            screen, GOLD, (x, y), 3
        )

    drawBear(WIDTH // 2 - 25, 50)

    drawCenteredText(
        'ADVENTURE COMPLETE!',
        largeFont, GOLD, 145
    )

    drawCenteredText(
        'You are the Berry Master!',
        titleFont, LIGHTBROWN, 200
    )

    drawCenteredText(
        'All five forests completed!',
        font, WHITE, 245
    )

    drawCenteredText(
        'Final Score: ' + str(totalScore),
        titleFont, GOLD, 310
    )

    drawCenteredText(
        'High Score: ' + str(highScore),
        font, WHITE, 350
    )

    drawCenteredText(
        'Berries Collected: ' + str(foodCollected),
        font, WHITE, 390
    )

    drawButton(restartButton, 'NEW ADVENTURE')

    drawCenteredText(
        'Press R to play again',
        font, GRASS, 550
    )

    drawCenteredText(
        'Press M for main menu',
        font, WHITE, 585
    )

    drawCenteredText(
        'Thanks for exploring the woods!',
        font, LIGHTBROWN, 680
    )


# =======================================
# GAMEPLAY UPDATE
# =======================================

def updateGame():
    """Update the timer, movement and scoring."""

    global timeLeft, gameState
    global levelScore, totalScore, highScore
    global foodCounter, foodCollected

    level = LEVELS[currentLevel]

    # Update the countdown.
    previousTime = timeLeft

    elapsedTime = time.monotonic() - startTime

    timeLeft = max(
        0, math.ceil(level['time'] - elapsedTime)
    )

    # Warning sound during the final ten seconds.
    if timeLeft != previousTime:

        if 0 < timeLeft <= 10:
            playSound('countdown')

    # Stop the game when time expires.
    if timeLeft == 0:

        gameState = 'gameover'
        playSound('gameover')
        return

    # Check movement keys.
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w] or keys[pygame.K_UP]:
        player.y -= MOVE_SPEED

    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        player.y += MOVE_SPEED

    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        player.x -= MOVE_SPEED

    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        player.x += MOVE_SPEED

    # Keep the bear inside the playable area.
    player.clamp_ip(playArea)

    # Generate new berries.
    foodCounter += 1

    if foodCounter >= NEW_FOOD:

        foodCounter = 0
        foods.append(createFood())

    # Check berry collisions.
    for food in foods[:]:

        if player.colliderect(food['rect']):

            points = food['points']

            levelScore += points
            totalScore += points
            foodCollected += 1

            playSound(points)

            # Floating points.
            pointMessages.append({
                'points': points,
                'color': food['color'],
                'x': food['rect'].x,
                'y': food['rect'].y,
                'life': 40
            })

            foods.remove(food)

            # Update the session high score.
            if totalScore > highScore:
                highScore = totalScore

    # Check whether the level goal was reached.
    if levelScore >= level['target']:

        # Complete the entire adventure.
        if currentLevel == len(LEVELS) - 1:

            gameState = 'victory'
            playSound('victory')

        # Otherwise advance to the next level.
        else:

            gameState = 'levelcomplete'
            playSound('levelup')


def drawGame():
    """Draw all active game objects."""

    drawForest()

    for food in foods:
        drawBerry(food)

    drawBear(player.x, player.y)

    drawPointMessages()
    drawScoreboard()


# =======================================
# PREPARE AUDIO
# =======================================

setupAudio()
startMusic()

# =======================================
# MAIN GAME LOOP
# =======================================

while True:

    # Check all keyboard and mouse events.
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            quitGame()

        if event.type == pygame.KEYDOWN:

            # Global controls.
            if event.key == pygame.K_ESCAPE:
                quitGame()

            elif event.key == pygame.K_b:
                toggleMusic()

            elif event.key == pygame.K_v:
                toggleSounds()

            elif event.key == pygame.K_m:
                gameState = 'menu'

            elif event.key == pygame.K_r:

                if gameState != 'menu':
                    playSound('click')
                    startAdventure()

            # Main menu controls.
            elif gameState == 'menu':

                if event.key == pygame.K_RETURN:

                    playSound('click')
                    startAdventure()

            # Level complete controls.
            elif gameState == 'levelcomplete':

                if event.key == pygame.K_RETURN:

                    playSound('click')
                    nextLevel()

            # Game over and victory controls.
            elif gameState in ['gameover', 'victory']:

                if event.key == pygame.K_RETURN:

                    playSound('click')
                    startAdventure()

            # Hidden control.
            elif gameState == 'playing':

                if event.key == pygame.K_x:

                    player.left = random.randint(
                        0, WIDTH - player.width
                    )

                    player.top = random.randint(
                        HUD_HEIGHT,
                        HEIGHT - player.height
                    )

        # Mouse button controls.
        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if gameState == 'menu':

                    if playButton.collidepoint(event.pos):

                        playSound('click')
                        startAdventure()

                elif gameState == 'levelcomplete':

                    if nextButton.collidepoint(event.pos):

                        playSound('click')
                        nextLevel()

                elif gameState in ['gameover', 'victory']:

                    if restartButton.collidepoint(event.pos):

                        playSound('click')
                        startAdventure()

    # Update active gameplay.
    if gameState == 'playing':
        updateGame()

    # Display the correct game screen.
    if gameState == 'menu':
        drawMenu()

    elif gameState == 'playing':
        drawGame()

    elif gameState == 'levelcomplete':
        drawLevelComplete()

    elif gameState == 'gameover':
        drawGameOver()

    elif gameState == 'victory':
        drawVictory()

    # Update the display.
    pygame.display.flip()

    # Limit the frame rate.
    clock.tick(FPS)