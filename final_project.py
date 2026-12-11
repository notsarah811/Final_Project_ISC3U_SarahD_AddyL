import pygame # type: ignore
import turtle
import random
import time

#-----PYGAME SETUP-----
pygame.init()
pygame.mixer.init()

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Final Assignment")
clock = pygame.time.Clock()

pygame.mixer.music.load("housewife.mp3")
pygame.mixer.music.set_volume(0.5)




#-----VARIABLES-----
running = True

menu = True
song_menu = False
game_started = False
settings_menu = False
shop_menu = False

start_time = time.time()
current_time = 0
l_key_spawn_time = 5
ml_key_spawn_time = 5
mr_key_spawn_time = 5
r_key_spawn_time = 5
key_current_time = 0

key_speed = 5

l_bigkey_height = 1000
ml_bigkey_height = 1000
mr_bigkey_height = 1000
r_bigkey_height = 1000

l_bigkey_y = -1000
ml_bigkey_y = -1000
mr_bigkey_y = -1000
r_bigkey_y = -1000

l_key_spawn = [5.5, 6.75, 8, 8.5, 13.5, 13.75]
ml_key_spawn = [5.65, 6.75, 13.5 ]
mr_key_spawn = [5.80, 6.5, 9.5, 10.3, 11.1, 13.3]
r_key_spawn = [6.5, 9.9, 10.7, 11.1, 11.5, 13, 13.75]

l_bigkey_spawn = [0, ]
ml_bigkey_spawn = [0, 9, 13.9]
mr_bigkey_spawn = [0, 13.9]
r_bigkey_spawn = [0, ]

piano_keys_l = []
piano_keys_ml = []
piano_keys_mr = []
piano_keys_r = []

#-----MUSIC-----aa
if game_started == True:
    pygame.mixer.music.play(-1)

#-----COLOURS-----
YELLOW = (238,175,97)
SALMON = (251,144,98)
CORAL = (238,93,108)
PINK = (206,73,147)
PURPLE = (166, 81, 189)
DARK_PURPLE = (42,10,77)
TEAL = (114, 178, 181)

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


#-----FUNCTIONS-----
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


#-----GAME LOOP-----
while running:
    # t.showturtle()
    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    screen.fill(PINK)

    if menu == True:
        screen.fill(PINK)
        menu_screen_image = pygame.image.load("final_project_menu.png")
        menu_screen_image = pygame.transform.scale(menu_screen_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(menu_screen_image, (0, 0))

        play_button = pygame.Rect(102, 367, 188, 40)
        settings_button = pygame.Rect(102, 418, 188, 40)
        shop_button = pygame.Rect(102, 468, 188, 40)
        quit_button = pygame.Rect(102, 519, 188, 40)   

        if event.type == pygame.MOUSEBUTTONDOWN:
            if play_button.collidepoint(event.pos):
                song_menu = True
                menu = False
            elif settings_button.collidepoint(event.pos):
                settings_menu = True
                menu = False
            elif shop_button.collidepoint(event.pos):
                shop_menu = True
                menu = False
            elif quit_button.collidepoint(event.pos):
                running = False

    if song_menu == True:
        screen.fill(PINK)
        song_menu_image = pygame.image.load("song_menu.png")
        song_menu_image = pygame.transform.scale(song_menu_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        screen.blit(song_menu_image, (0, 0))
       
        pygame.draw.rect(screen, YELLOW, (50, 400, 50, 50))
        song_play_button = pygame.Rect(50, 400, 50, 50)
        if event.type == pygame.MOUSEBUTTONDOWN:
                    if song_play_button.collidepoint(event.pos):
                        song_menu = False
                        game_started = True


        

    """
    pygame.draw.rect(screen, YELLOW, (50, 400, 50, 50))
    pygame.draw.rect(screen, SALMON, (100, 400, 50, 50))
    pygame.draw.rect(screen, CORAL, (150, 400, 50, 50))
    pygame.draw.rect(screen, PINK, (200, 400, 50, 50))
    pygame.draw.rect(screen, PURPLE, (250, 400, 50, 50))
    pygame.draw.rect(screen, DARK_PURPLE, (300, 400, 50, 50))
    pygame.draw.rect(screen, TEAL, (350, 400, 50, 50))
    """
    if game_started == True:
        draw_sunset_background()


        pygame.draw.rect(screen, WHITE, (0, (SCREEN_HEIGHT - 125), 400, 125))
        
        pygame.draw.rect(screen, BLACK, (100, (SCREEN_HEIGHT - 125), 4, 125))
        pygame.draw.rect(screen, BLACK, (200, (SCREEN_HEIGHT - 125), 4, 125))
        pygame.draw.rect(screen, BLACK, (300, (SCREEN_HEIGHT - 125), 4, 125))



        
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

    
    clock.tick(60)
    # Update the display
    pygame.display.flip()
            
            
# Close Pygame
    
pygame.quit()

