from pickle import TRUE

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

pygame.mixer.music.load("ebwtrtw.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

#-----VARIABLES-----
running = True
key_speed = 3
FPS = 60
TARGET_Y = 575
START_Y = -100

menu = True
song_menu = False
game_started = False
settings_menu = False
shop_menu = False
TARGET_Y = 575
START_Y = -100

start_time = time.time()
current_time = 0
l_key_spawn_time = 5
ml_key_spawn_time = 5
mr_key_spawn_time = 5
r_key_spawn_time = 5
key_current_time = 0



# Time it takes for a tile to fall from START_Y (-100) to TARGET_Y (575)
FALL_TIME = (TARGET_Y - START_Y) / (key_speed * FPS)
             #distance              #speed per frame   
l_bigkey_height = 1000
ml_bigkey_height = 1000
mr_bigkey_height = 1000
r_bigkey_height = 1000

l_bigkey_y = -1000
ml_bigkey_y = -1000
mr_bigkey_y = -1000
r_bigkey_y = -1000


# Your exact manual hit timestamps (in seconds)

l_key_spawn  = [5.5, 6.75, 8.0, 8.5, 13.5, 13.75, 14.29, 16.43, 18.57, 20.71, 22.86, 25.0, 27.14, 29.29, 31.43, 35.71, 40.0, 44.29, 48.57, 52.86, 57.14, 61.43, 65.71, 67.86, 70.0, 72.14, 74.29, 76.43, 78.57, 80.71, 82.86, 85.0, 87.14, 89.29, 91.43, 93.57, 95.71, 97.86, 100.0, 102.14, 104.29, 106.43, 108.57, 112.86, 117.14, 121.43, 125.71, 130.0, 134.29, 138.57, 142.86, 145.0, 147.14, 149.29, 151.43, 153.57, 155.71, 157.86, 160.0, 162.14, 164.29, 166.43, 168.57, 170.71, 175.0, 179.29, 183.57, 187.86, 192.14, 195.36, 197.5, 199.64, 201.79, 203.93, 206.07, 208.21, 210.36, 212.5, 214.64, 216.79, 218.93, 221.07, 223.21, 225.36, 227.5, 229.64, 233.93, 238.21, 242.5]
ml_key_spawn = [5.65, 6.75, 13.5, 14.82, 16.96, 19.11, 21.25, 23.39, 25.54, 27.68, 29.82, 32.5, 36.79, 41.07, 45.36, 49.64, 53.93, 58.21, 62.5, 66.25, 68.39, 70.54, 72.68, 74.82, 76.96, 79.11, 81.25, 83.39, 85.54, 87.68, 89.82, 91.96, 94.11, 96.25, 98.39, 100.54, 102.68, 104.82, 106.96, 109.64, 113.93, 118.21, 122.5, 126.79, 131.07, 135.36, 139.64, 143.39, 145.54, 147.68, 149.82, 151.96, 154.11, 156.25, 158.39, 160.54, 162.68, 164.82, 166.96, 169.11, 171.79, 176.07, 180.36, 184.64, 188.93, 193.21, 195.89, 198.04, 200.18, 202.32, 204.46, 206.61, 208.75, 210.89, 213.04, 215.18, 217.32, 219.46, 221.61, 223.75, 225.89, 228.04, 230.71, 235.0, 239.29, 243.57]
mr_key_spawn = [5.8, 6.5, 9.5, 10.3, 11.1, 13.3, 15.36, 17.5, 19.64, 21.79, 23.93, 26.07, 28.21, 30.36, 33.57, 37.86, 42.14, 46.43, 50.71, 55.0, 59.29, 63.57, 66.79, 68.93, 71.07, 73.21, 75.36, 77.5, 79.64, 81.79, 83.93, 86.07, 88.21, 90.36, 92.5, 94.64, 96.79, 98.93, 101.07, 103.21, 105.36, 107.5, 110.71, 115.0, 119.29, 123.57, 127.86, 132.14, 136.43, 140.71, 143.93, 146.07, 148.21, 150.36, 152.5, 154.64, 156.79, 158.93, 161.07, 163.21, 165.36, 167.5, 169.64, 172.86, 177.14, 181.43, 185.71, 190.0, 194.29, 196.43, 198.57, 200.71, 202.86, 205.0, 207.14, 209.29, 211.43, 213.57, 215.71, 217.86, 220.0, 222.14, 224.29, 226.43, 228.57, 231.79, 236.07, 240.36, 244.64]
r_key_spawn  = [6.5, 9.9, 10.7, 11.1, 11.5, 13.0, 13.75, 15.89, 18.04, 20.18, 22.32, 24.46, 26.61, 28.75, 30.89, 34.64, 38.93, 43.21, 47.5, 51.79, 56.07, 60.36, 64.64, 67.32, 69.46, 71.61, 73.75, 75.89, 78.04, 80.18, 82.32, 84.46, 86.61, 88.75, 90.89, 93.04, 95.18, 97.32, 99.46, 101.61, 103.75, 105.89, 108.04, 111.79, 116.07, 120.36, 124.64, 128.93, 133.21, 137.5, 141.79, 144.46, 146.61, 148.75, 150.89, 153.04, 155.18, 157.32, 159.46, 161.61, 163.75, 165.89, 168.04, 170.18, 173.93, 178.21, 182.5, 186.79, 191.07, 194.82, 196.96, 199.11, 201.25, 203.39, 205.54, 207.68, 209.82, 211.96, 214.11, 216.25, 218.39, 220.54, 222.68, 224.82, 226.96, 229.11, 232.86, 237.14, 241.43, 245.71]


# Defined missing big-key lists (add timestamps here when ready)
l_bigkey_spawn  = []
ml_bigkey_spawn = []
mr_bigkey_spawn = []
r_bigkey_spawn  = []
# Sort lists from earliest to latest
for spawn_list in [
    l_key_spawn, ml_key_spawn, mr_key_spawn, r_key_spawn,
    l_bigkey_spawn, ml_bigkey_spawn, mr_bigkey_spawn, r_bigkey_spawn
]:
    spawn_list.sort()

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

running = TRUE

#GAME LOOP
while running:
    # t.showturtle()
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    #start_time = pygame.mixer.music.get_pos() #in milliseconds
    
    draw_sunset_background()

# Draw piano key deck at the bottom
    pygame.draw.rect(screen, WHITE, (0, (SCREEN_HEIGHT - 125), 400, 125))
        
    pygame.draw.rect(screen, BLACK, (100, (SCREEN_HEIGHT - 125), 4, 125))
    pygame.draw.rect(screen, BLACK, (200, (SCREEN_HEIGHT - 125), 4, 125))
    pygame.draw.rect(screen, BLACK, (300, (SCREEN_HEIGHT - 125), 4, 125))



    #Target hitboxes    
    left_key = pygame.Rect(25, 575, 50, 100)
    l_key_x = 25
    l_key_y = -100

    mid_left_key = pygame.Rect(125, 575, 50, 100)
    ml_key_x = 125
    ml_key_y = -100

    mid_right_key = pygame.Rect(225, 575, 50, 100)
    mr_key_x = 225
    mr_key_y = -100

    right_key = pygame.Rect(325, 575, 50, 100)
    r_key_x = 325
    r_key_y = -100
        
        

    #Design of the keys
    pygame.draw.rect(screen, BLACK, (left_key))
    pygame.draw.rect(screen, BLACK, (mid_left_key))
    pygame.draw.rect(screen, BLACK, (mid_right_key))
    pygame.draw.rect(screen, BLACK, (right_key))

    keys = pygame.key.get_pressed()

    #Highlight Pressed keys   
    if keys[pygame.K_a]:
        pygame.draw.rect(screen, TEAL, (left_key))
    if keys[pygame.K_f]:
        pygame.draw.rect(screen, TEAL, (mid_left_key))

    if keys[pygame.K_j]:
        pygame.draw.rect(screen, TEAL, (mid_right_key))

        if keys[pygame.K_l]:
            pygame.draw.rect(screen, TEAL, (right_key))

     # ----- SPAWN KEYS -----
    elapsed_time = time.time() - start_time

        #LEFT KEY
    """
        current_time = time.time()
        if current_time >= l_key_spawn_time:
            piano_keys_l.append([l_key_x, l_key_y])
            l_key_spawn_time = current_time + 2
        """

    current_time = time.time()
    spawn_time = current_time - start_time
    if len(l_key_spawn) > 0:
            if spawn_time >= l_key_spawn[0]:
                piano_keys_l.append([l_key_x, l_key_y, "short"])
                l_key_spawn.pop(0)

        #MID-LEFT KEY
    if len(ml_key_spawn) > 0:
            if spawn_time >= ml_key_spawn[0]:
                piano_keys_ml.append([ml_key_x, ml_key_y, "short"])
                ml_key_spawn.pop(0)

        #MID-RIGHT KEY
    if len(mr_key_spawn) > 0:
            if spawn_time >= mr_key_spawn[0]:
                piano_keys_mr.append([mr_key_x, mr_key_y, "short"])
                mr_key_spawn.pop(0)

        #RIGHT KEY
    if len(r_key_spawn) > 0:
            if spawn_time >= r_key_spawn[0]:
                piano_keys_r.append([r_key_x, r_key_y, "short"])
                r_key_spawn.pop(0)




        #Left Key
    if len(l_bigkey_spawn) > 0:
            if spawn_time >= l_bigkey_spawn[0]:
                piano_keys_l.append([l_key_x, l_bigkey_y, "big"])
                l_bigkey_spawn.pop(0)

        #MID-LEFT KEY
    if len(ml_bigkey_spawn) > 0:
            if spawn_time >= ml_bigkey_spawn[0]:
                piano_keys_ml.append([ml_key_x, ml_bigkey_y, "big"])
                print(ml_bigkey_spawn[0])
                ml_bigkey_spawn.pop(0)

        #MID-RIGHT KEY
    if len(mr_bigkey_spawn) > 0:
            if spawn_time >= mr_bigkey_spawn[0]:
                piano_keys_mr.append([mr_key_x, mr_bigkey_y, "big"])
                mr_bigkey_spawn.pop(0)

        #RIGHT KEY
    if len(r_bigkey_spawn) > 0:
            if spawn_time >= r_bigkey_spawn[0]:
                piano_keys_r.append([r_key_x, r_bigkey_y, "big"])
                r_bigkey_spawn.pop(0)


    #left lane
    for key in piano_keys_l: #checks direction of bullet and moves it accordingly
            if key[2] == "short":
                key[1] += key_speed
                key_hitbox = pygame.Rect(25, key[1], 50, 100)
                if key_hitbox.colliderect(left_key) and keys[pygame.K_a]:
                    piano_keys_l.remove(key)
                pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))
            elif key[2] == "big":
                key[1] += key_speed
                key_hitbox = pygame.Rect(25, key[1], 50, l_bigkey_height)
                if key_hitbox.colliderect(left_key) and keys[pygame.K_a]:
                    l_bigkey_height -= key_speed
                    if l_bigkey_height <= 50:
                        piano_keys_l.remove(key)
                        l_bigkey_height = 1000
                pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, l_bigkey_height))

    #mid-left lane
    for key in piano_keys_ml:
            if key[2] == "short":
                key[1] += key_speed
                key_hitbox = pygame.Rect(125, key[1], 50, 100)
                if key_hitbox.colliderect(mid_left_key) and keys[pygame.K_f]:
                        piano_keys_ml.remove(key)
                pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))
            elif key[2] == "big":
                key[1] += key_speed
                key_hitbox = pygame.Rect(125, key[1], 50, ml_bigkey_height)
                if key_hitbox.colliderect(mid_left_key) and keys[pygame.K_f]:
                    ml_bigkey_height -= key_speed
                    if ml_bigkey_height <= 50:
                        piano_keys_ml.remove(key)
                        ml_bigkey_height = 1000
                pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, ml_bigkey_height))
    #mid-right lane
    for key in piano_keys_mr:
            if key[2] == "short":
                key[1] += key_speed
                key_hitbox = pygame.Rect(225, key[1], 50, 100)
                if key_hitbox.colliderect(mid_right_key) and keys[pygame.K_j]:
                    piano_keys_mr.remove(key)
                pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))
            elif key[2] == "big":
                key[1] += key_speed
                key_hitbox = pygame.Rect(225, key[1], 50, mr_bigkey_height)
                if key_hitbox.colliderect(mid_right_key) and keys[pygame.K_j]:
                    mr_bigkey_height -= key_speed
                    if mr_bigkey_height <= 50:
                        piano_keys_mr.remove(key)
                        mr_bigkey_height = 1000
                pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, mr_bigkey_height))
    #right lane
    for key in piano_keys_r:
            if key[2] == "short":
                key[1] += key_speed
                key_hitbox = pygame.Rect(325, key[1], 50, 100)
                if key_hitbox.colliderect(right_key) and keys[pygame.K_l]:
                    piano_keys_r.remove(key)
                pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))
            elif key[2] == "big":
                key[1] += key_speed
                key_hitbox = pygame.Rect(325, key[1], 50, r_bigkey_height)
                if key_hitbox.colliderect(right_key) and keys[pygame.K_l]:
                    r_bigkey_height -= key_speed
                    if r_bigkey_height <= 50:
                        piano_keys_r.remove(key)
                        r_bigkey_height = 1000
                pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, r_bigkey_height))

        
    """
        
        for key in piano_keys: 
            print(piano_keys)
            #key[1] += 1
            pygame.draw.rect(screen, TEAL, (key[0], key[1], 50, 100))

        """
    piano_keys_l = [key for key in piano_keys_l if 0 < key[0] < SCREEN_WIDTH - 50 and key[1] < SCREEN_HEIGHT]
    piano_keys_ml = [key for key in piano_keys_ml if 0 < key[0] < SCREEN_WIDTH - 50 and key[1] < SCREEN_HEIGHT]
    piano_keys_mr = [key for key in piano_keys_mr if 0 < key[0] < SCREEN_WIDTH - 50 and key[1] < SCREEN_HEIGHT]
    piano_keys_r = [key for key in piano_keys_r if 0 < key[0] < SCREEN_WIDTH - 50 and key[1] < SCREEN_HEIGHT]
    # Cleans up off screen keys
    
    clock.tick(60)
    # Update the display
    pygame.display.flip()
            
            
# Close Pygame
    
pygame.quit()