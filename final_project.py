import pygame # type: ignore
import turtle
import random
import time

#PYGAME SETUP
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

#initializes spawn times
start_time = time.time()
l_key_spawn_time = start_time + 2
ml_key_spawn_time = start_time + 4
mr_key_spawn_time = start_time + 6
r_key_spawn_time = start_time + 8

key_speed = 3

#VARIABLEs
running = True
piano_keys_l = []
piano_keys_ml = []
piano_keys_mr = []
piano_keys_r = []


#COLOURS
YELLOW = (238, 175, 97)
SALMON = (251, 144, 98)
CORAL = (238, 93, 108)
PINK = (206, 73, 147)
PURPLE = (166, 81, 189)
DARK_PURPLE = (42, 10, 77)
TEAL = (114, 178, 181)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# t = turtle.Turtle()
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
# Horizon ines across the bottom of the sun
    pygame.draw.rect(screen, SALMON, (110, 445, 180, 6))
    pygame.draw.rect(screen, SALMON, (110, 460, 180, 10))
    pygame.draw.rect(screen, SALMON, (110, 480, 180, 14))

    # Ocean Floor at the bottom
    pygame.draw.rect(screen, DARK_PURPLE, (0, 520, SCREEN_WIDTH, 180))
    pygame.draw.line(screen, TEAL, (0, 520), (SCREEN_WIDTH, 520), 4)



#GAME LOOP
while running:
    # t.showturtle()
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    pygame.mixer.music.play(-1)

    start_time = pygame.mixer.music.get_pos() #in milliseconds
    
    draw_sunset_background()

    """
    pygame.draw.rect(screen, YELLOW, (50, 400, 50, 50))
    pygame.draw.rect(screen, SALMON, (100, 400, 50, 50))
    pygame.draw.rect(screen, CORAL, (150, 400, 50, 50))
    pygame.draw.rect(screen, PINK, (200, 400, 50, 50))
    pygame.draw.rect(screen, PURPLE, (250, 400, 50, 50))
    pygame.draw.rect(screen, DARK_PURPLE, (300, 400, 50, 50))
    pygame.draw.rect(screen, TEAL, (350, 400, 50, 50))
    """

    pygame.draw.rect(screen, WHITE, (0, (SCREEN_HEIGHT - 125), 400, 125))
    
    pygame.draw.rect(screen, BLACK, (100, (SCREEN_HEIGHT - 125), 4, 125))
    pygame.draw.rect(screen, BLACK, (200, (SCREEN_HEIGHT - 125), 4, 125))
    pygame.draw.rect(screen, BLACK, (300, (SCREEN_HEIGHT - 125), 4, 125))
     # Hit zones (targets)
  
    l_key_x = 25
    l_key_y = 0

    mid_left_key = pygame.Rect(125, 575, 50, 100)
    ml_key_x = 125
    ml_key_y = 0

    mid_right_key = pygame.Rect(225, 575, 50, 100)
    mr_key_x = 225
    mr_key_y = 0

    right_key = pygame.Rect(325, 575, 50, 100)
    r_key_x = 325
    r_key_y = 0
    
    pygame.draw.rect(screen, BLACK, (left_key))
    pygame.draw.rect(screen, BLACK, (mid_left_key))
    pygame.draw.rect(screen, BLACK, (mid_right_key))
    pygame.draw.rect(screen, BLACK, (right_key))

    keys = pygame.key.get_pressed()

    
    if keys[pygame.K_a]:
        pygame.draw.rect(screen, TEAL, (left_key))
    if keys[pygame.K_f]:
        pygame.draw.rect(screen, TEAL, (mid_left_key))

    if keys[pygame.K_j]:
        pygame.draw.rect(screen, TEAL, (mid_right_key))

    if keys[pygame.K_l]:
        pygame.draw.rect(screen, TEAL, (right_key))
    
    #LEFT KEY
    """
    current_time = time.time()
    if current_time >= l_key_spawn_time:
        piano_keys_l.append([l_key_x, l_key_y])
        l_key_spawn_time = current_time + 2
    """

    current_time = time.time()
    if current_time >= l_key_spawn_time:
        piano_keys_l.append([l_key_x, l_key_y])
        l_key_spawn_time = current_time + 2

    #MID-LEFT KEY
    if current_time >= ml_key_spawn_time:
        piano_keys_ml.append([ml_key_x, ml_key_y])
        ml_key_spawn_time = current_time + 4

    #LEFT KEY
    if current_time >= mr_key_spawn_time:
        piano_keys_mr.append([mr_key_x, mr_key_y])
        mr_key_spawn_time = current_time + 6

    #LEFT KEY
    if current_time >= r_key_spawn_time:
        piano_keys_r.append([r_key_x, r_key_y])
        r_key_spawn_time = current_time + 8
            
    for key in piano_keys_l: #checks direction of bullet and moves it accordingly
        key[1] += key_speed
        key_hitbox = pygame.Rect(25, key[1], 50, 100)
        if key_hitbox.colliderect(left_key) and keys[pygame.K_a]:
            piano_keys_l.remove(key)
        pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))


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


    
    """
    
    for key in piano_keys: 
        print(piano_keys)
        #key[1] += 1
        pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))

    """
    piano_keys_l = [key for key in piano_keys_l if 0 < key[0] < SCREEN_WIDTH - 50 and 0 < key[1] < SCREEN_HEIGHT]
    piano_keys_ml = [key for key in piano_keys_ml if 0 < key[0] < SCREEN_WIDTH - 50 and 0 < key[1] < SCREEN_HEIGHT]
    piano_keys_mr = [key for key in piano_keys_mr if 0 < key[0] < SCREEN_WIDTH - 50 and 0 < key[1] < SCREEN_HEIGHT]
    piano_keys_r = [key for key in piano_keys_r if 0 < key[0] < SCREEN_WIDTH - 50 and 0 < key[1] < SCREEN_HEIGHT]

   
    clock.tick(60)
    # Update the display
    pygame.display.flip()
            
            
# Close Pygame
    
pygame.quit()

