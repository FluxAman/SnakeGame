import pygame

##### Scene Start #####
TITLE_SIZE = 128
TITLE_COLOR = '#ffffff'

DIFFICULTY_BUTTON_SIZE = pygame.Vector2(150, 60)
DIFFICULTY_BUTTON_COLOR = '#3afcdf'
DIFFICULTY_BUTTON_HOVER_COLOR = '#50ffef'
DIFFICULTY_BUTTON_TEXT_COLOR = '#1a3a2a'

# Difficulty speeds (milliseconds per move)
DIFFICULTY_SPEEDS = {
    'Easy': 400,
    'Medium': 250,
    'Hard': 150
}
#######################

##### Scene Game #####
TILESIZE = 32
SIZEX = 20
SIZEY = 20

SCORE_POS = (20, 20)

WIN_WID = SIZEX * TILESIZE
WIN_HEI = SIZEY * TILESIZE

SNAKE_HEAD_COLOR = '#fffffd'
SNAKE_BODY_COLOR = '#cccccc'
FRUIT_COLOR = '#ff00ff'
SCORE_COLOR = '#bbffbb'

UP = pygame.K_w
DOWN = pygame.K_s
LEFT = pygame.K_a
RIGHT = pygame.K_d
#######################
