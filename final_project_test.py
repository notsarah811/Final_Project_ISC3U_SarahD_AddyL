import pygame # type: ignore
import random
import time

# PYGAME SETUP
pygame.init()
pygame.mixer.init()

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Final Assignment")
clock = pygame.time.Clock()

pygame.mixer.music.load("housewife.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

# FIX 1: Populated spawn lists with timestamps (in seconds) so tiles actually spawn
l_key_spawn = [1.0, 3.0, 5.0, 7.0]
ml_key_spawn = [1.5, 3.5, 5.5, 7.5]
mr_key_spawn = [2.0, 4.0, 6.0, 8.0]
r_key_spawn = [2.5, 4.5, 6.5, 8.5]

key_speed = 3

# VARIABLES
running = True
piano_keys_l = []
piano_keys_ml = []
piano_keys_mr = []
piano_keys_r = []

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

# FIX 2: Moved hit zone definitions outside the loop and removed duplicate code
left_key = pygame.Rect(25, 575, 50, 100)
mid_left_key = pygame.Rect(125, 575, 50, 100)
mid_right_key = pygame.Rect(225, 575, 50, 100)
right_key = pygame.Rect(325, 575, 50, 100)

l_key_x, l_key_y = 25, 0
ml_key_x, ml_key_y = 125, 0
mr_key_x, mr_key_y = 225, 0
r_key_x, r_key_y = 325, 0

# GAME LOOP
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # FIX 3: Removed pygame.mixer.music.play(-1) from the loop so the song doesn't restart 60 times a second.
    # FIX 4: Converted get_pos() from milliseconds to seconds (/ 1000.0) so it matches your spawn times.
    spawn_time = pygame.mixer.music.get_pos() / 1000.0

    draw_sunset_background()

    # Draw piano key deck at the bottom
    pygame.draw.rect(screen, WHITE, (0, SCREEN_HEIGHT - 125, 400, 125))
    pygame.draw.rect(screen, BLACK, (100, SCREEN_HEIGHT - 125, 4, 125))
    pygame.draw.rect(screen, BLACK, (200, SCREEN_HEIGHT - 125, 4, 125))
    pygame.draw.rect(screen, BLACK, (300, SCREEN_HEIGHT - 125, 4, 125))

    # Draw black hit zones
    pygame.draw.rect(screen, BLACK, left_key)
    pygame.draw.rect(screen, BLACK, mid_left_key)
    pygame.draw.rect(screen, BLACK, mid_right_key)
    pygame.draw.rect(screen, BLACK, right_key)

    keys = pygame.key.get_pressed()

    # Highlight hit zones when pressed
    if keys[pygame.K_a]:
        pygame.draw.rect(screen, TEAL, left_key)
    if keys[pygame.K_f]:
        pygame.draw.rect(screen, TEAL, mid_left_key)
    if keys[pygame.K_j]:
        pygame.draw.rect(screen, TEAL, mid_right_key)
    if keys[pygame.K_l]:
        pygame.draw.rect(screen, TEAL, right_key)

    # SPAWN TILES
    if len(l_key_spawn) > 0 and spawn_time >= l_key_spawn[0]:
        piano_keys_l.append([l_key_x, l_key_y])
        l_key_spawn.pop(0)

    if len(ml_key_spawn) > 0 and spawn_time >= ml_key_spawn[0]:
        piano_keys_ml.append([ml_key_x, ml_key_y])
        ml_key_spawn.pop(0)

    if len(mr_key_spawn) > 0 and spawn_time >= mr_key_spawn[0]:
        piano_keys_mr.append([mr_key_x, mr_key_y])
        mr_key_spawn.pop(0)

    if len(r_key_spawn) > 0 and spawn_time >= r_key_spawn[0]:
        piano_keys_r.append([r_key_x, r_key_y])
        r_key_spawn.pop(0)

    # UPDATE & DRAW TILES
    # FIX 5: Iterated over copies of the lists (e.g., piano_keys_l[:]) so removing hit tiles doesn't skip the next tile.
    # FIX 6: Changed all lanes to check their own specific keys (K_a, K_f, K_j, K_l) instead of K_a for everything.
    
    for key in piano_keys_l[:]:
        key[1] += key_speed
        key_hitbox = pygame.Rect(25, key[1], 50, 100)
        if key_hitbox.colliderect(left_key) and keys[pygame.K_a]:
            piano_keys_l.remove(key)
        else:
            pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))

    for key in piano_keys_ml[:]:
        key[1] += key_speed
        key_hitbox = pygame.Rect(125, key[1], 50, 100)
        if key_hitbox.colliderect(mid_left_key) and keys[pygame.K_f]:
            piano_keys_ml.remove(key)
        else:
            pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))

    for key in piano_keys_mr[:]:
        key[1] += key_speed
        key_hitbox = pygame.Rect(225, key[1], 50, 100)
        if key_hitbox.colliderect(mid_right_key) and keys[pygame.K_j]:
            piano_keys_mr.remove(key)
        else:
            pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))

    for key in piano_keys_r[:]:
        key[1] += key_speed
        key_hitbox = pygame.Rect(325, key[1], 50, 100)
        if key_hitbox.colliderect(right_key) and keys[pygame.K_l]:
            piano_keys_r.remove(key)
        else:
            pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))

    # Clean up off-screen tiles
    piano_keys_l = [key for key in piano_keys_l if key[1] < SCREEN_HEIGHT]
    piano_keys_ml = [key for key in piano_keys_ml if key[1] < SCREEN_HEIGHT]
    piano_keys_mr = [key for key in piano_keys_mr if key[1] < SCREEN_HEIGHT]
    piano_keys_r = [key for key in piano_keys_r if key[1] < SCREEN_HEIGHT]

    clock.tick(60)
    pygame.display.flip()

pygame.quit()
