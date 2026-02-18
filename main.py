import pygame
import math
import random

# Initialize the pygame
pygame.init()

# creating the screen
screen = pygame.display.set_mode((850, 650))

# Background
background = pygame.image.load("background2.jpg").convert_alpha()

# Title and Icon
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load("ufo.png")
pygame.display.set_icon(icon)

# Player
playerImg = pygame.image.load("player.png").convert_alpha()
playerImg = pygame.transform.scale(playerImg, (105, 116))
playerX = 365
playerY = 500
playerX_change = 0

# Invader
invaderImg = pygame.image.load("invader.png").convert_alpha()
invaderImg = pygame.transform.scale(invaderImg, (60, 64))
invaderX = random.randint(0, 800)
invaderY = random.randint(50, 150)
invaderX_change = 7
invaderY_change = 40

# Bullet

# Ready - You can't see the bullet on the screen
# Fire - The bullet is currently moving

bullet12Img = pygame.image.load("bullet12.png").convert_alpha()
bullet12Img = pygame.transform.scale(bullet12Img, (32, 32))
bullet12X = 0
bullet12Y = 480
bullet12X_change = 0
bullet12Y_change = 10
bullet12_state = "ready"

score = 0


def player(player_x, player_y):
    screen.blit(playerImg, (player_x, player_y))


def invader(x, y):
    screen.blit(invaderImg, (x, y))


def fire_bullet12(x, y):
    global bullet12_state
    bullet12_state = "fire"
    screen.blit(bullet12Img, (x + 36, y + 1))


def isCollision(invaderX, invaderY, bullet12X, bullet12Y):
    distance = math.sqrt(math.pow(invaderY - bullet12X, 2)) + math.pow(invaderY - bullet12Y, 2)
    if distance < 27:
        return True
    else:
        return False


# Game Loop
running = True

while running:

    # RGB
    screen.fill((0, 0, 0))
    # Background Image
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # if keystroke is pressed whether it is right or left
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -10
            if event.key == pygame.K_RIGHT:
                playerX_change = +10
            if event.key == pygame.K_SPACE:
                if bullet12_state == "ready":
                    # Get the current x coordinate of the spaceship
                    bullet12X = playerX
                fire_bullet12(bullet12X, bullet12Y)

            if event.key == pygame.K_LEFT or event.type == pygame.K_RIGHT:
                playerX_change = -10

        # Checking for Boundaries for Spaceship so it doesnt go out of bounds
        playerX += playerX_change

        if playerX <= 0:
            playerX = 0
        elif playerX >= 750:
            playerX = 750

        # Invader Movement 
        invaderX += invaderX_change

        if invaderX <= 0:
            invaderX_change = 10
            invaderY += invaderY_change
        elif invaderX >= 750:
            invaderX_change = -10
            invaderY += invaderY_change

        # Bullet Movement
        if bullet12Y <= 0:
            bullet12Y = 480
            bullet12_state = "ready"

        if bullet12_state == "fire":
            fire_bullet12(bullet12X, bullet12Y)
            bullet12Y -= bullet12Y_change

        # Collision
        collision = isCollision(invaderX, invaderY, bullet12X, bullet12Y)
        if collision:
            bullet12Y = 480
            bullet12_state = "ready"
            score += 1
            print(score)
            invaderX = random.randint(0, 800)
            invaderY = random.randint(50, 150)

        player(playerX, playerY)
        invader(invaderX, invaderY)

        pygame.display.update()


def loadify(imgname):
    return pygame.image.load(imgname).convert_alpha()
