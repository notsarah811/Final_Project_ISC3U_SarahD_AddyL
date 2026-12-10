import random
import time
import pygame  # type: ignore

# PYGAME SETUP
pygame.init()
pygame.mixer.init()

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Final Assignment")
clock = pygame.time.Clock()

# Load and start music BEFORE the game loop so it doesn't restart every frame
try:
    pygame.mixer.music.load("housewife.mp3")
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)
except pygame.error:
    print("Warning: 'housewife.mp3' not found. Running without audio.")

# VARIABLES
running = True
piano_keys_l = []
piano_keys_ml = []
piano_keys_mr = []
piano_keys_r = []

# Initialize spawn times relative to current time
start_time = time.time()
l_key_spawn_time = start_time + 2
ml_key_spawn_time = start_time + 4
mr_key_spawn_time = start_time + 6
r_key_spawn_time = start_time + 8

key_speed = 3

# COLOURS
YELLOW = (238, 175, 97)
SALMON = (251, 144, 98)
CORAL = (238, 93, 108)
PINK = (206, 73, 147)
PURPLE = (166, 81, 189)
DARK_PURPLE = (42, 10, 77)
TEAL = (114, 178, 181)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


def draw_sunset_background():
    """Draws a layered Miami sunset sky and sun."""
    # Sky stripes
    pygame.draw.rect(screen, DARK_PURPLE, (0, 0, SCREEN_WIDTH, 140))
    pygame.draw.rect(screen, PURPLE, (0, 140, SCREEN_WIDTH, 110))
    pygame.draw.rect(screen, PINK, (0, 250, SCREEN_WIDTH, 100))
    pygame.draw.rect(screen, CORAL, (0, 350, SCREEN_WIDTH, 90))
    pygame.draw.rect(screen, SALMON, (0, 440, SCREEN_WIDTH, 80))

    # Retro Sunset Sun
    pygame.draw.circle(screen, YELLOW, (SCREEN_WIDTH // 2, 430), 85)

    # Horizon lines across the bottom of the sun
    pygame.draw.rect(screen, SALMON, (110, 445, 180, 6))
    pygame.draw.rect(screen, SALMON, (110, 460, 180, 10))
    pygame.draw.rect(screen, SALMON, (110, 480, 180, 14))

    # Ocean Floor at the bottom
    pygame.draw.rect(screen, DARK_PURPLE, (0, 520, SCREEN_WIDTH, 180))
    pygame.draw.line(screen, TEAL, (0, 520), (SCREEN_WIDTH, 520), 4)


# GAME LOOP
while running:
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw background (replaces screen.fill(PINK))
    draw_sunset_background()

    # Draw piano key deck at the bottom
    pygame.draw.rect(screen, WHITE, (0, SCREEN_HEIGHT - 125, 400, 125))
    pygame.draw.rect(screen, BLACK, (100, SCREEN_HEIGHT - 125, 4, 125))
    pygame.draw.rect(screen, BLACK, (200, SCREEN_HEIGHT - 125, 4, 125))
    pygame.draw.rect(screen, BLACK, (300, SCREEN_HEIGHT - 125, 4, 125))

    # Hit zones (targets)
    left_key = pygame.Rect(25, 575, 50, 100)
    mid_left_key = pygame.Rect(125, 575, 50, 100)
    mid_right_key = pygame.Rect(225, 575, 50, 100)
    right_key = pygame.Rect(325, 575, 50, 100)

    pygame.draw.rect(screen, BLACK, left_key)
    pygame.draw.rect(screen, BLACK, mid_left_key)
    pygame.draw.rect(screen, BLACK, mid_right_key)
    pygame.draw.rect(screen, BLACK, right_key)

    # Highlight hit zones when pressed
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        pygame.draw.rect(screen, TEAL, left_key)
    if keys[pygame.K_f]:
        pygame.draw.rect(screen, TEAL, mid_left_key)
    if keys[pygame.K_j]:
        pygame.draw.rect(screen, TEAL, mid_right_key)
    if keys[pygame.K_l]:
        pygame.draw.rect(screen, TEAL, right_key)

    # Spawn falling notes
    current_time = time.time()
    if current_time >= l_key_spawn_time:
        piano_keys_l.append([25, 0])
        l_key_spawn_time = current_time + 2

    if current_time >= ml_key_spawn_time:
        piano_keys_ml.append([125, 0])
        ml_key_spawn_time = current_time + 4

    if current_time >= mr_key_spawn_time:
        piano_keys_mr.append([225, 0])
        mr_key_spawn_time = current_time + 6

    if current_time >= r_key_spawn_time:
        piano_keys_r.append([325, 0])
        r_key_spawn_time = current_time + 8

    # Update, check collisions, and draw falling notes (iterating over copies [:])
    for key in piano_keys_l[:]:
        key[1] += key_speed
        key_hitbox = pygame.Rect(key[0], key[1], 50, 100)
        if key_hitbox.colliderect(left_key) and keys[pygame.K_a]:
            piano_keys_l.remove(key)
        else:
            pygame.draw.rect(screen, TEAL, key_hitbox)

    for key in piano_keys_ml[:]:
        key[1] += key_speed
        key_hitbox = pygame.Rect(key[0], key[1], 50, 100)
        if key_hitbox.colliderect(mid_left_key) and keys[pygame.K_f]:
            piano_keys_ml.remove(key)
        else:
            pygame.draw.rect(screen, TEAL, key_hitbox)

    for key in piano_keys_mr[:]:
        key[1] += key_speed
        key_hitbox = pygame.Rect(key[0], key[1], 50, 100)
        if key_hitbox.colliderect(mid_right_key) and keys[pygame.K_j]:
            piano_keys_mr.remove(key)
        else:
            pygame.draw.rect(screen, TEAL, key_hitbox)

    for key in piano_keys_r[:]:
        key[1] += key_speed
        key_hitbox = pygame.Rect(key[0], key[1], 50, 100)
        if key_hitbox.colliderect(right_key) and keys[pygame.K_l]:
            piano_keys_r.remove(key)
        else:
            pygame.draw.rect(screen, TEAL, key_hitbox)

    # Remove notes that fall off the bottom of the screen
    piano_keys_l = [key for key in piano_keys_l if key[1] < SCREEN_HEIGHT]
    piano_keys_ml = [key for key in piano_keys_ml if key[1] < SCREEN_HEIGHT]
    piano_keys_mr = [key for key in piano_keys_mr if key[1] < SCREEN_HEIGHT]
    piano_keys_r = [key for key in piano_keys_r if key[1] < SCREEN_HEIGHT]

    clock.tick(60)
    pygame.display.flip()

pygame.quit()
