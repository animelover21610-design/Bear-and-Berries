# Bear's Berry Adventure

import pygame
import sys
import random
import time
import math

# Initialize pygame.
pygame.init()
clock = pygame.time.Clock()

# Window settings.
WIDTH = 500
HEIGHT = 650
HUD_HEIGHT = 100

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bear's Berry Adventure")

# Colors.
WHITE = (255, 255, 255)
BLACK = (30, 25, 20)
GREEN = (114, 166, 46)
BLUE = (64, 94, 172)
YELLOW = (230, 190, 40)
ORANGE = (231, 134, 44)
PURPLE = (133, 70, 172)
RED = (255, 60, 60)

GRASS = (183, 217, 155)
DARKGRASS = (168, 206, 140)
FOREST = (41, 62, 48)
LEAF = (55, 125, 57)
PANEL = (53, 79, 60)

BROWN = (169, 112, 70)
DARKBROWN = (119, 71, 39)
LIGHTBROWN = (233, 196, 157)

# Fonts.
font = pygame.font.Font(None, 26)
smallFont = pygame.font.Font(None, 22)
titleFont = pygame.font.Font(None, 32)
largeFont = pygame.font.Font(None, 50)

# Game settings.
GAME_TIME = 60
MOVE_SPEED = 6
FOOD_SIZE = 26
NEW_FOOD = 40

# Berry types and point values.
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

# Create the playing area.
playArea = pygame.Rect(
    0, HUD_HEIGHT, WIDTH, HEIGHT - HUD_HEIGHT
)

# Create the bear.
player = pygame.Rect(225, 300, 50, 50)

# Game variables.
score = 0
highScore = 0
foodCollected = 0
foodCounter = 0
gameOver = False
timeLeft = GAME_TIME

foods = []
pointMessages = []

# Woodland decorations.
trees = [
    (15, 135),
    (485, 190),
    (15, 360),
    (485, 460),
    (25, 610),
    (475, 610)
]

flowers = []
grassPatches = []

# Generate decorative flowers.
for i in range(30):
    flowers.append((
        random.randint(15, WIDTH - 15),
        random.randint(HUD_HEIGHT + 20, HEIGHT - 15)
    ))

# Generate decorative grass patches.
for i in range(20):
    grassPatches.append((
        random.randint(0, WIDTH),
        random.randint(HUD_HEIGHT + 30, HEIGHT)
    ))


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


# =======================================
# WOODLAND BACKGROUND
# =======================================

def drawForest():
    """Draw the woodland background."""

    screen.fill(GRASS)

    # Draw patches of darker grass.
    for x, y in grassPatches:
        pygame.draw.ellipse(
            screen, DARKGRASS,
            (x - 35, y - 20, 70, 40)
        )

    # Draw woodland flowers.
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

    # Draw woodland trees.
    for x, y in trees:

        pygame.draw.rect(
            screen, DARKBROWN,
            (x - 6, y, 12, 30)
        )

        pygame.draw.circle(
            screen, LEAF,
            (x, y - 8), 25
        )

        pygame.draw.circle(
            screen, (73, 142, 80),
            (x - 8, y - 15), 17
        )


# =======================================
# BEAR CHARACTER
# =======================================

def drawBear():
    """Draw the bear character."""

    x = player.x
    y = player.y

    # Shadow.
    pygame.draw.ellipse(
        screen, (130, 165, 105),
        (x + 3, y + 43, 44, 10)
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

    # Inside of the ears.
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
    """Generate a random berry based on rarity."""

    foodType = random.choices(
        FOOD_TYPES,
        weights=[
            food['chance'] for food in FOOD_TYPES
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

    # Berry shadow.
    pygame.draw.ellipse(
        screen, (130, 165, 105),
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

    # Berry highlights.
    pygame.draw.circle(
        screen, WHITE, (x - 8, y - 5), 2
    )

    pygame.draw.circle(
        screen, WHITE, (x + 4, y - 5), 2
    )

    pygame.draw.circle(
        screen, WHITE, (x - 2, y + 3), 2
    )


# =======================================
# SCOREBOARD
# =======================================

def drawScoreboard():
    """Display the score, high score and timer."""

    # Scoreboard background.
    pygame.draw.rect(
        screen, FOREST,
        (0, 0, WIDTH, HUD_HEIGHT)
    )

    drawCenteredText(
        "Bear's Berry Adventure",
        titleFont, LIGHTBROWN, 17
    )

    drawText(
        'Score: ' + str(score),
        font, WHITE, 15, 35
    )

    drawText(
        'High Score: ' + str(highScore),
        font, YELLOW, 280, 35
    )

    drawText(
        'Berries: ' + str(foodCollected),
        font, WHITE, 15, 65
    )

    # Change the timer color.
    if timeLeft <= 10:
        timerColor = RED
    else:
        timerColor = WHITE

    drawText(
        'Time Left: ' + str(timeLeft) + 's',
        font, timerColor, 280, 65
    )

    # Countdown progress bar.
    barWidth = int((timeLeft / GAME_TIME) * WIDTH)

    pygame.draw.rect(
        screen, BLACK,
        (0, 92, WIDTH, 8)
    )

    pygame.draw.rect(
        screen, timerColor,
        (0, 92, barWidth, 8)
    )


def drawPointMessages():
    """Display floating point notifications."""

    for message in pointMessages[:]:

        drawText(
            '+' + str(message['points']),
            font,
            BLACK,
            message['x'] + 1,
            message['y'] + 1
        )

        drawText(
            '+' + str(message['points']),
            font,
            message['color'],
            message['x'],
            message['y']
        )

        message['y'] -= 1
        message['life'] -= 1

        if message['life'] <= 0:
            pointMessages.remove(message)


# =======================================
# RESET GAME
# =======================================

def resetGame():
    """Start a new game and reset the timer."""

    global score, foodCollected, foodCounter
    global gameOver, startTime, timeLeft

    score = 0
    foodCollected = 0
    foodCounter = 0
    gameOver = False
    timeLeft = GAME_TIME

    player.topleft = (225, 300)

    foods.clear()
    pointMessages.clear()

    # Generate starting berries.
    for i in range(20):
        foods.append(createFood())

    # Start the countdown.
    startTime = time.monotonic()


# =======================================
# QUIT GAME
# =======================================

def quitGame():
    """Close the game and display final results."""

    print()
    print("BEAR'S BERRY ADVENTURE")
    print('--------------------------')
    print('Final Score:', score)
    print('High Score:', highScore)
    print('Berries Collected:', foodCollected)
    print('--------------------------')
    print('Thanks for playing!')

    pygame.quit()
    sys.exit()


# =======================================
# MAIN MENU
# =======================================

def showMenu():
    """Display the main menu and instructions."""

    startButton = pygame.Rect(
        100, 165, 300, 45
    )

    while True:

        # Check menu events.
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                quitGame()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    quitGame()

                if event.key == pygame.K_RETURN:
                    return

            # Allow the player to click Play Game.
            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1:
                    if startButton.collidepoint(event.pos):
                        return

        # Draw woodland background.
        drawForest()

        # Draw main menu panel.
        pygame.draw.rect(
            screen, FOREST,
            (35, 10, 430, HEIGHT - 20),
            border_radius=20
        )

        # Draw the bear at the top.
        oldPosition = player.topleft

        player.topleft = (225, 25)
        drawBear()

        player.topleft = oldPosition

        # Game title.
        drawCenteredText(
            "Bear's Berry Adventure",
            titleFont, LIGHTBROWN, 100
        )

        drawCenteredText(
            'A cozy woodland adventure',
            font, GRASS, 130
        )

        # Highlight the button when hovered over.
        if startButton.collidepoint(
                pygame.mouse.get_pos()):

            buttonColor = LIGHTBROWN

        else:
            buttonColor = GRASS

        # Draw the Play Game button.
        pygame.draw.rect(
            screen, buttonColor,
            startButton,
            border_radius=10
        )

        playText = titleFont.render(
            'PLAY GAME', True, FOREST
        )

        screen.blit(
            playText,
            playText.get_rect(
                center=startButton.center
            )
        )

        # Instructions panel.
        pygame.draw.rect(
            screen, PANEL,
            (50, 225, 400, 145),
            border_radius=10
        )

        drawCenteredText(
            'HOW TO PLAY',
            titleFont, LIGHTBROWN, 245
        )

        drawCenteredText(
            'Collect as many berries as possible!',
            smallFont, WHITE, 275
        )

        drawCenteredText(
            'You have 60 seconds!',
            smallFont, WHITE, 295
        )

        drawCenteredText(
            'WASD or Arrow Keys - Move',
            smallFont, WHITE, 315
        )

        drawCenteredText(
            'R - Restart Adventure',
            smallFont, WHITE, 335
        )

        drawCenteredText(
            'M - Main Menu   ESC - Quit',
            smallFont, WHITE, 355
        )

        # Berry guide panel.
        pygame.draw.rect(
            screen, PANEL,
            (50, 380, 400, 190),
            border_radius=10
        )

        drawCenteredText(
            'BERRY GUIDE',
            titleFont, LIGHTBROWN, 400
        )

        y = 420

        for berry in FOOD_TYPES:

            # Create a sample berry.
            sampleBerry = {
                'rect': pygame.Rect(
                    65, y, 26, 26
                ),
                'color': berry['color'],
                'points': berry['points']
            }

            drawBerry(sampleBerry)

            # Berry name.
            drawText(
                berry['name'],
                font, WHITE, 105, y + 4
            )

            # Berry point value.
            if berry['points'] == 100:
                pointColor = (215, 165, 255)
            else:
                pointColor = LIGHTBROWN

            drawText(
                str(berry['points']) + ' pts',
                font, pointColor, 350, y + 4
            )

            y += 28

        # Bottom instructions.
        drawCenteredText(
            'Press ENTER to begin',
            font, GRASS, 595
        )

        drawCenteredText(
            'Press ESC to quit',
            smallFont, LIGHTBROWN, 620
        )

        pygame.display.flip()
        clock.tick(40)


# =======================================
# GAME OVER SCREEN
# =======================================

def drawGameOver():
    """Display the final game results."""

    pygame.draw.rect(
        screen, FOREST, playArea
    )

    # Draw the bear.
    oldPosition = player.topleft

    player.topleft = (225, 120)
    drawBear()

    player.topleft = oldPosition

    drawCenteredText(
        'TIME IS UP!',
        largeFont, LIGHTBROWN, 205
    )

    drawCenteredText(
        'Great job, little bear!',
        titleFont, WHITE, 250
    )

    # Results panel.
    pygame.draw.rect(
        screen, PANEL,
        (65, 275, 370, 145),
        border_radius=15
    )

    drawCenteredText(
        'Final Score: ' + str(score),
        titleFont, WHITE, 305
    )

    drawCenteredText(
        'High Score: ' + str(highScore),
        font, YELLOW, 350
    )

    drawCenteredText(
        'Berries Collected: ' + str(foodCollected),
        font, WHITE, 390
    )

    drawCenteredText(
        'Press R to play again',
        font, GRASS, 470
    )

    drawCenteredText(
        'Press M for main menu',
        font, WHITE, 505
    )

    drawCenteredText(
        'Press ESC to quit',
        font, WHITE, 540
    )

    drawCenteredText(
        'Thanks for exploring the woods!',
        smallFont, LIGHTBROWN, 605
    )


# =======================================
# START THE GAME
# =======================================

# Display the menu before starting the timer.
showMenu()

# Start the first adventure.
resetGame()


# =======================================
# MAIN GAME LOOP
# =======================================

while True:

    # Check keyboard and window events.
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            quitGame()

        if event.type == pygame.KEYDOWN:

            # Exit the game.
            if event.key == pygame.K_ESCAPE:
                quitGame()

            # Restart the adventure.
            if event.key == pygame.K_r:
                resetGame()

            # Return to the main menu.
            if event.key == pygame.K_m:
                showMenu()
                resetGame()

            # Hidden cheat code.
            if event.key == pygame.K_x and not gameOver:

                player.left = random.randint(
                    0, WIDTH - player.width
                )

                player.top = random.randint(
                    HUD_HEIGHT,
                    HEIGHT - player.height
                )

    # Calculate the remaining time.
    if not gameOver:

        elapsedTime = time.monotonic() - startTime

        timeLeft = max(
            0, math.ceil(GAME_TIME - elapsedTime)
        )

        # Stop the game when time expires.
        if timeLeft == 0:
            gameOver = True

    # Only allow gameplay while time remains.
    if not gameOver:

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

        # Keep the bear inside the playing area.
        player.clamp_ip(playArea)

        # Generate additional berries.
        foodCounter += 1

        if foodCounter >= NEW_FOOD:

            foodCounter = 0
            foods.append(createFood())

        # Check berry collisions.
        for food in foods[:]:

            if player.colliderect(food['rect']):

                # Award points.
                score += food['points']
                foodCollected += 1

                # Create a floating point message.
                pointMessages.append({
                    'points': food['points'],
                    'color': food['color'],
                    'x': food['rect'].x,
                    'y': food['rect'].y,
                    'life': 40
                })

                # Remove collected berry.
                foods.remove(food)

                # Update the high score.
                if score > highScore:
                    highScore = score

    # Draw woodland background.
    drawForest()

    # Draw berries.
    for food in foods:
        drawBerry(food)

    # Draw the bear.
    drawBear()

    # Draw floating points.
    if not gameOver:
        drawPointMessages()

    # Draw scoreboard and timer.
    drawScoreboard()

    # Display game over screen.
    if gameOver:
        drawGameOver()

    # Update the display.
    pygame.display.flip()

    # Limit the game to 40 frames per second.
    clock.tick(40)