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
HEIGHT = 600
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

BROWN = (169, 112, 70)
DARKBROWN = (119, 71, 39)
LIGHTBROWN = (233, 196, 157)

# Fonts.
font = pygame.font.Font(None, 26)
titleFont = pygame.font.Font(None, 32)
largeFont = pygame.font.Font(None, 50)

# Game settings.
GAME_TIME = 60
MOVE_SPEED = 6
FOOD_SIZE = 26
NEW_FOOD = 40

# Berry types.
FOOD_TYPES = [
    {'color': GREEN, 'points': 10, 'chance': 45},
    {'color': BLUE, 'points': 25, 'chance': 25},
    {'color': YELLOW, 'points': 50, 'chance': 15},
    {'color': ORANGE, 'points': 75, 'chance': 10},
    {'color': PURPLE, 'points': 100, 'chance': 5}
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

# Create permanent woodland decorations.
trees = [
    (15, 135),
    (485, 190),
    (15, 360),
    (485, 460),
    (25, 565),
    (475, 565)
]

flowers = []
grassPatches = []

for i in range(30):
    flowers.append((
        random.randint(15, WIDTH - 15),
        random.randint(HUD_HEIGHT + 20, HEIGHT - 15)
    ))

for i in range(20):
    grassPatches.append((
        random.randint(0, WIDTH),
        random.randint(HUD_HEIGHT + 30, HEIGHT)
    ))


# ---------------------------------------
# WOODLAND BACKGROUND
# ---------------------------------------

def drawForest():
    # Draw the grassy background.
    screen.fill(GRASS)

    # Draw patches of darker grass.
    for x, y in grassPatches:
        pygame.draw.ellipse(
            screen, DARKGRASS,
            (x - 35, y - 20, 70, 40)
        )

    # Draw little woodland flowers.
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

    # Draw trees.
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


# ---------------------------------------
# BEAR CHARACTER
# ---------------------------------------

def drawBear():
    # Get the bear's current position.
    x = player.x
    y = player.y

    # Draw the bear's shadow.
    pygame.draw.ellipse(
        screen, (130, 165, 105),
        (x + 3, y + 43, 44, 10)
    )

    # Draw the body.
    pygame.draw.ellipse(
        screen, BROWN,
        (x + 7, y + 20, 36, 30)
    )

    # Draw the stomach.
    pygame.draw.ellipse(
        screen, LIGHTBROWN,
        (x + 15, y + 26, 20, 21)
    )

    # Draw the feet.
    pygame.draw.ellipse(
        screen, DARKBROWN,
        (x + 5, y + 40, 16, 10)
    )

    pygame.draw.ellipse(
        screen, DARKBROWN,
        (x + 29, y + 40, 16, 10)
    )

    # Draw the ears.
    pygame.draw.circle(
        screen, DARKBROWN,
        (x + 9, y + 8), 9
    )

    pygame.draw.circle(
        screen, DARKBROWN,
        (x + 41, y + 8), 9
    )

    # Draw the inside of the ears.
    pygame.draw.circle(
        screen, LIGHTBROWN,
        (x + 9, y + 8), 5
    )

    pygame.draw.circle(
        screen, LIGHTBROWN,
        (x + 41, y + 8), 5
    )

    # Draw the head.
    pygame.draw.circle(
        screen, BROWN,
        (x + 25, y + 20), 21
    )

    # Draw the muzzle.
    pygame.draw.ellipse(
        screen, LIGHTBROWN,
        (x + 13, y + 23, 24, 15)
    )

    # Draw the eyes.
    pygame.draw.circle(
        screen, BLACK,
        (x + 16, y + 17), 3
    )

    pygame.draw.circle(
        screen, BLACK,
        (x + 34, y + 17), 3
    )

    # Add little highlights to the eyes.
    pygame.draw.circle(
        screen, WHITE,
        (x + 15, y + 16), 1
    )

    pygame.draw.circle(
        screen, WHITE,
        (x + 33, y + 16), 1
    )

    # Draw the nose.
    pygame.draw.ellipse(
        screen, BLACK,
        (x + 21, y + 25, 8, 5)
    )

    # Draw a little smile.
    pygame.draw.arc(
        screen, DARKBROWN,
        (x + 18, y + 27, 14, 8),
        math.pi, 2 * math.pi, 2
    )

    # Draw rosy cheeks.
    pygame.draw.circle(
        screen, (210, 140, 120),
        (x + 10, y + 25), 3
    )

    pygame.draw.circle(
        screen, (210, 140, 120),
        (x + 40, y + 25), 3
    )


# ---------------------------------------
# BERRIES
# ---------------------------------------

def createFood():
    # Select a berry based on its rarity.
    foodType = random.choices(
        FOOD_TYPES,
        weights=[food['chance'] for food in FOOD_TYPES],
        k=1
    )[0]

    foodRect = pygame.Rect(
        random.randint(0, WIDTH - FOOD_SIZE),
        random.randint(HUD_HEIGHT, HEIGHT - FOOD_SIZE),
        FOOD_SIZE,
        FOOD_SIZE
    )

    return {
        'rect': foodRect,
        'color': foodType['color'],
        'points': foodType['points']
    }


def drawBerry(food):
    # Get the berry's position and color.
    x, y = food['rect'].center
    color = food['color']

    # Draw the berry's shadow.
    pygame.draw.ellipse(
        screen, (130, 165, 105),
        (x - 12, y + 8, 24, 6)
    )

    # Draw a cluster of round berries.
    pygame.draw.circle(
        screen, color, (x - 6, y - 3), 7
    )

    pygame.draw.circle(
        screen, color, (x + 6, y - 3), 7
    )

    pygame.draw.circle(
        screen, color, (x, y + 5), 7
    )

    # Draw the leaves.
    pygame.draw.ellipse(
        screen, LEAF,
        (x - 10, y - 13, 10, 6)
    )

    pygame.draw.ellipse(
        screen, LEAF,
        (x + 1, y - 13, 10, 6)
    )

    # Add highlights to the berries.
    pygame.draw.circle(
        screen, WHITE, (x - 8, y - 5), 2
    )

    pygame.draw.circle(
        screen, WHITE, (x + 4, y - 5), 2
    )

    pygame.draw.circle(
        screen, WHITE, (x - 2, y + 3), 2
    )


# ---------------------------------------
# SCORING AND TIMER
# ---------------------------------------

def drawText(text, textFont, color, x, y):
    textSurface = textFont.render(text, True, color)
    screen.blit(textSurface, (x, y))


def drawScoreboard():
    # Draw the scoreboard.
    pygame.draw.rect(
        screen, FOREST,
        (0, 0, WIDTH, HUD_HEIGHT)
    )

    title = titleFont.render(
        "Bear's Berry Adventure",
        True, LIGHTBROWN
    )

    screen.blit(
        title,
        title.get_rect(center=(WIDTH // 2, 17))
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

    # Draw the countdown bar.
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
    # Display floating points when collecting berries.
    for message in pointMessages[:]:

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


# ---------------------------------------
# GAME OVER AND RESTART
# ---------------------------------------

def resetGame():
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

    for i in range(20):
        foods.append(createFood())

    startTime = time.monotonic()


def drawGameOver():
    # Draw the game over background.
    pygame.draw.rect(screen, FOREST, playArea)

    messages = [
        ('TIME IS UP!', largeFont, LIGHTBROWN, 165),
        ('Great job, little bear!', font, WHITE, 220),
        ('Final Score: ' + str(score), font, WHITE, 275),
        ('High Score: ' + str(highScore), font, YELLOW, 315),
        ('Berries Collected: ' + str(foodCollected),
         font, WHITE, 355),
        ('Press R to play again', font, WHITE, 445),
        ('Press ESC to quit', font, WHITE, 480)
    ]

    for message, textFont, color, y in messages:

        text = textFont.render(message, True, color)

        textRect = text.get_rect(
            center=(WIDTH // 2, y)
        )

        screen.blit(text, textRect)


def quitGame():
    print()
    print("BEAR'S BERRY ADVENTURE")
    print('--------------------------')
    print('Final Score:', score)
    print('High Score:', highScore)
    print('Berries Collected:', foodCollected)
    print('Thanks for playing!')

    pygame.quit()
    sys.exit()


# ---------------------------------------
# MAIN GAME LOOP
# ---------------------------------------

resetGame()

while True:

    # Check for events.
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            quitGame()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                quitGame()

            if event.key == pygame.K_r:
                resetGame()

            # Teleport the bear.
            if event.key == pygame.K_x and not gameOver:

                player.left = random.randint(
                    0, WIDTH - player.width
                )

                player.top = random.randint(
                    HUD_HEIGHT, HEIGHT - player.height
                )

    # Calculate remaining time.
    if not gameOver:

        elapsedTime = time.monotonic() - startTime

        timeLeft = max(
            0, math.ceil(GAME_TIME - elapsedTime)
        )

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

        # Generate new berries.
        foodCounter += 1

        if foodCounter >= NEW_FOOD:
            foodCounter = 0
            foods.append(createFood())

        # Check whether the bear collected any berries.
        for food in foods[:]:

            if player.colliderect(food['rect']):

                score += food['points']
                foodCollected += 1

                # Create a floating point notification.
                pointMessages.append({
                    'points': food['points'],
                    'color': food['color'],
                    'x': food['rect'].x,
                    'y': food['rect'].y,
                    'life': 40
                })

                foods.remove(food)

                # Update the high score.
                if score > highScore:
                    highScore = score

    # Draw the woodland background.
    drawForest()

    # Draw all the berries.
    for food in foods:
        drawBerry(food)

    # Draw the bear.
    drawBear()

    # Draw floating points.
    if not gameOver:
        drawPointMessages()

    # Draw the scoreboard.
    drawScoreboard()

    # Draw the game over screen.
    if gameOver:
        drawGameOver()

    # Update the display.
    pygame.display.flip()

    # Limit the game to 40 frames per second.
    clock.tick(40)