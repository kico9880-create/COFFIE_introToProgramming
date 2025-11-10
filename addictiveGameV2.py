# import the pygame library
from pickle import FALSE
import pygame

# import random module for generating random positions
import random

# initialize pygame
pygame.init()

# initialize mixer for sound effects
pygame.mixer.init()

# load the mp3 file for sound effect
sound_effect = pygame.mixer.Sound("/Users/kimberlysheridan/Documents/CU Boulder/ATLAS - Social Impact Program/ATLS 5650/Python/purchase-succesful-ingame-230550.mp3")

# set up the game window dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))

# set the window title
pygame.display.set_caption("Target Practice")

# game settings
dark_mode = False
optimized_mode = False

# color schemes
def get_colors():
    if optimized_mode: 
        # colorblind-friendly palette
        return{
            'background_color': (240, 240, 240), # light gray background
            'target_outer': (0, 114, 178), # blue outer circle
            'target_inner': (213, 94, 0), # orange inner circle
            'score_text': (0, 0, 0), # black text for score
            'missed_text': (204, 121, 167), # pink text for missed targets tally
            'game_over': (204, 121, 167), # pink text for game over text
            'instructions_text': (0, 114, 178), # blue text for instructions
            'menu_background': (200, 200, 200), # medium gray menu background
            'menu_text': (0, 0, 0), # black for menu text
            'menu_highlight': (0, 113, 178) # blue text color for toggled settings in menu
        }
    elif dark_mode: 
        # dark mode palette
        return {
            'background_color': (20, 20, 30), # dark blue-gray background
            'target_outer': (255, 70, 70), # bright red outer circle
            'target_inner': (255, 200, 0), # yellow inner circle
            'score_text': (200, 200, 200), # light gray text for score
            'missed_text': (255, 100, 100), # light red for missed targets tally
            'game_over': (255, 70, 70), # bright red for game over text
            'instructions_text': (100, 200, 255), # light blue text for instructions
            'menu_background': (40, 40, 50), # dark gray menu background
            'menu_text': (200, 200, 200), # light gray for menu text
            'menu_highlight': (100, 200, 255) # light blue text color for toggled settings in menu
        }
    else:
        # default palette
        return {
            'background_color': (0, 128, 128), # teal background
            'target_outer': (255, 0, 0), # red outer circle
            'target_inner': (255, 0, 0), # red inner circle
            'score_text': (50, 50, 50), # dark gray text for score
            'missed_text': (255, 0, 0), # red for missed targets tally
            'game_over': (255, 0, 0), # red game over text
            'instructions_text': (50, 225, 255), # dark blue text for instructions
            'menu_background': (100, 150, 150), # medium teal menu background
            'menu_text': (255, 255, 255), # white for menu text
            'menu_highlight': (255, 255, 0) # yellow text color for toggled settings in menu
        }

# call initial colors
colors = get_colors()

# target properties
target_radius = 40 # size of the target
target_lifetime = 6000 # time target stays on screen (starting time = 6 seconds)
min_lifetime = 1500 # minimum amount of time target stays on screen--gets unreasonably difficult
lifetime_reduction = 500 # decreases by .5 seconds with every level up

# create a list to store multiple targets
# each target is a list with [x_position, y_position]
targets = []

# define function for creating targets
def create_target():
    # generate random position for each target
    x = random.randint(target_radius, screen_width - target_radius)
    y = random.randint(target_radius, screen_height - target_radius)
    # save the current time when this target is created
    spawn_time = pygame.time.get_ticks()
    # add this target to the list
    targets.append([x,y, spawn_time])

# create 3 starting targets
for i in range(3):
    create_target()

# score tracking
score = 0 # start with 0 points
missed_targets = 0 # count how many targets disappeared before click

# establish starting game state
game_over = False
menu_open = False
# track when the menu was opened
pause_time = 0 

# set up font for displaying score and game over
font = pygame.font.Font(None, 56)
game_over_font = pygame.font.Font(None, 72)
menu_font = pygame.font.Font(None, 48)

# create a clock object to control frame rate
clock = pygame.time.Clock()

# variable to control the game loop
running = True

# create title screen text function
def draw_text(text, font, color, surface, x, y):
    # create image of text
    text_obj = font.render(text, True, color)
    # create surface for text
    text_rect = text_obj.get_rect()
    # centers surface at x, y coordinates
    text_rect.center = (x, y)
    # place text onto screen surface
    surface.blit(text_obj, text_rect)

# create settings menu function
def draw_menu():
    # create semi-transparent overlay
    overlay = pygame.Surface((screen_width, screen_height)) # sets size of surface for menu overlay
    overlay.set_alpha(200) # set transparency level
    overlay.fill(colors['menu_background']) # set overlay color
    screen.blit(overlay, (0, 0)) # set overlay position

    # menu title
    draw_text("SETTINGS", game_over_font, colors['menu_text'], screen, screen_width // 2, 150)

    # dark mode option
    dark_mode_text = "Dark Mode: " + ("ON" if dark_mode else "OFF")
    dark_mode_color = colors['menu_highlight'] if dark_mode else colors['menu_text']
    draw_text(dark_mode_text, menu_font, dark_mode_color, screen, screen_width // 2, 280)
    draw_text("Press 'D' to toggle", font, colors['menu_text'], screen, screen_width // 2, 330)

    # optimized mode option (for visual accessibility)
    optimized_text = "Optimized Mode: " + ("ON" if optimized_mode else "OFF")
    optimized_color = colors['menu_highlight'] if optimized_mode else colors['menu_text']
    draw_text(optimized_text, menu_font, optimized_color, screen, screen_width // 2, 400)
    draw_text("Press 'O' to toggle", font, colors['menu_text'], screen, screen_width // 2, 450)

    # menu instructions
    draw_text("Press 'M' to close menu", font, colors['instructions_text'], screen, screen_width // 2, 530)

# create title screen function
def title_screen():
    running = True
    while running: 
        for event in pygame.event.get():
            # exit pygame when user clicks x
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            # starts game when user taps spacebar
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = False # stops title screen function

        # make background teal
        screen.fill(colors['background_color'])

        # define title screen text characteristics
        draw_text("Target Practice", font, ((0, 50, 180)), screen, screen_width // 2, screen_height // 3.5)
        draw_text("Click the center of the target", font, ((0, 220, 120)), screen, screen_width // 2, screen_height // 2.55)
        draw_text("before it disappears.", font, ((0, 220, 120)), screen, screen_width // 2, screen_height // 2.2)
        draw_text("Don't miss too many!", font, ((0, 220, 120)), screen, screen_width // 2, screen_height // 1.92)
        draw_text("Press SPACE to start", font, colors['instructions_text'], screen, screen_width // 2, screen_height // 1.5)
        draw_text("Press 'M' anytime for settings", font, colors['instructions_text'], screen, screen_width // 2, screen_height // 1.3)
        pygame.display.flip()

# display title screen
title_screen()

# main game loop - runs continuously until player closes window
while running:
    # control the frame rate - limits to 60 frames per second, makes the game run at the same speed on all computers
    clock.tick(60)
    # get the current time
    current_time = pygame.time.get_ticks()
    # check for events (like mouse clicks, key presses, closing window)
    for event in pygame.event.get():
        # if player clicks the X button, exit main game loop
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            # bring up menu
            if event.key == pygame.K_m:
                if menu_open: 
                    # recalls pause time and subtracts from game clock to calculate how long menu was open when user closes menu
                    menu_duration = pygame.time.get_ticks() - pause_time
                    for target in targets:
                        # adds how long the menu was open to each target's lifespan to prevent immediate expiration after closing menu
                        target[2] += menu_duration 
                menu_open = not menu_open # toggles what action "m" keypress will initiate--if menu is closed, opens it, and vice versa

            # menu controls
            if menu_open:
                # triggers dark mode with "d" key press
                if event.key == pygame.K_d:
                    dark_mode = not dark_mode
                    # prevents both dark mode and optimized mode from running at the same time
                    if dark_mode and optimized_mode: 
                        optimized_mode = False
                    colors = get_colors()

                # triggers optimized mode with "o" key press
                elif event.key == pygame.K_o:
                    optimized_mode = not optimized_mode
                    # prevents both dark mode and optimized mode from running at the same time
                    if optimized_mode and dark_mode:
                        dark_mode = False
                    colors = get_colors()

            # create restart ability
            if not menu_open:
                if event.key == pygame.K_RETURN and game_over: # user presses enter key when the game is over
                    # reset score and missed targets, and end game over state
                    score = 0
                    missed_targets = 0
                    game_over = False
                    # clear targets list
                    targets = []
                    # recreate target
                    for i in range(3):
                        create_target()

        # only allow clicking if game is not over and menu is not open
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over and not menu_open:
            # get the position where the mouse was clicked
            mouse_x, mouse_y = pygame.mouse.get_pos()

            # check each target to see if it was clicked
            # loop backwards to remove targets
            for i in range(len(targets) - 1, -1, -1): 
                # get the current target's position
                target_x = targets[i][0]
                target_y = targets[i][1]

                # calculate the distance between the click and taget center using distance formula: sqrt((x2-x1)^2 + (y2-y1)^2)
                distance_x = mouse_x - target_x
                distance_y = mouse_y - target_y
                distance = (distance_x ** 2 + distance_y ** 2) ** 0.5

                # check if the click was inside this target
                if distance <= target_radius:
                    # increase the score by 1
                    score = score + 1
                    sound_effect.play()

                    # speed up target disappearance every 9 hits
                    if score % 9 == 0 and target_lifetime > min_lifetime:
                        # subtract lifetime reduction value from target lifetime value
                        target_lifetime -= lifetime_reduction
                        # ensure target lifetime does not fall below minimum lifetime value
                        if target_lifetime < min_lifetime:
                            target_lifetime = min_lifetime

                    # remove the clicked target from the list
                    targets.remove(targets[i])

                    # add a new target at a random position
                    new_x = random.randint(target_radius, screen_width - target_radius)
                    new_y = random.randint(target_radius, screen_height - target_radius)
                    new_spawn_time = pygame.time.get_ticks()
                    targets.append([new_x, new_y, new_spawn_time])
                    
                    # stop checking other targets once we hit one
                    break 

    # check for expired targets (only if game is not over and menu is not open)
    if not game_over and not menu_open:
        # loop backwards through targets to safely remove them
        for i in range(len(targets) - 1, -1, -1):
            # get when this target was created
            spawn_time = targets[i][2]

            # calculate how long this target has been on screen
            time_alive = current_time - spawn_time

            # check if target has been on screen too long
            if time_alive > target_lifetime: 
                # remove expired target
                targets.remove(targets[i])

                # increase missed target count
                missed_targets = missed_targets + 1

                # check if game over (5 or more targets missed)
                if missed_targets >= 5:
                    game_over = True
                else: 
                    # add a new target to replace the missed on
                    new_x = random.randint(target_radius, screen_width - target_radius)
                    new_y = random.randint(target_radius, screen_height - target_radius)
                    new_spawn_time = pygame.time.get_ticks()
                    targets.append([new_x, new_y, new_spawn_time])
    
    
    # fill the screen with background
    screen.fill(colors['background_color'])

    # draw all targets (only if game is not over)
    if not game_over: 
        for i in range(len(targets)):
            # get this target's position
            target_x = targets[i][0]
            target_y = targets[i][1]

            # draw the target circle as a bulseye with three circles 
            # largest, outer red circle (surface, color, center_position, radius)
            pygame.draw.circle(screen, colors['target_outer'], (target_x, target_y), target_radius)
            # middle circle (illusion of transparency)
            pygame.draw.circle(screen, colors['background_color'], (target_x, target_y), target_radius - 10)
            # inner red circle (smallest - the bullseye)
            pygame.draw.circle(screen, colors['target_inner'], (target_x, target_y), target_radius - 25)

    # create and draw the score text
    score_text = font.render("Score: " + str(score), True, colors['score_text'])
    screen.blit(score_text, (10, 10))

    # create and draw the missed targets text
    missed_text = font.render("Missed: " + str(missed_targets) + "/5", True, colors['score_text'])
    screen.blit(missed_text, (10, 60))

    # display game over message if game has ended
    if game_over:
        game_over_text = game_over_font.render("GAME OVER", True, colors['game_over'])
        final_score_text = font.render("Final Score: " + str(score), True, colors['score_text'])
        restart_text = font.render("Press ENTER to restart", True, colors['instructions_text'])

        # center the game over text on screen
        game_over_x = screen_width // 2 - game_over_text.get_width() // 2
        game_over_y = screen_height // 2 - 50
        screen.blit(game_over_text, (game_over_x, game_over_y))

        # center the final score below game over text
        final_score_x = screen_width // 2 - final_score_text.get_width() // 2
        final_score_y = screen_height // 2 + 10
        screen.blit(final_score_text, (final_score_x, final_score_y))

        # center the restart instructions below score text
        restart_text_x = screen_width // 2 - restart_text.get_width() // 2
        restart_text_y = screen_height // 2 + 70
        screen.blit(restart_text, (restart_text_x, restart_text_y))

    # create menu pop-up if menu is selected
    if menu_open:
        draw_menu()

    # update the display to show everything drawn
    pygame.display.flip()

# quit pygame when the loop ends
pygame.quit()
