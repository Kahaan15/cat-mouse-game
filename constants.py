import pygame

# Size the window to fit the user's screen (leaves room for the taskbar and title bar)
pygame.display.init()
_info = pygame.display.Info()
SCREEN_WIDTH = int(_info.current_w * 0.9)
SCREEN_HEIGHT = int(_info.current_h * 0.85)
FONT_04B_PATH = "assets/04b.ttf"
MOVES = ({'dx': 0, 'dy': -1}, {'dx': 0, 'dy': 1}, {'dx': -1, 'dy': 0}, {'dx': 1, 'dy': 0})
DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_GREY = (211, 211, 211)
DARK_GREY = (50, 50, 50)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GAME_BACKGROUND = (64, 35, 24)
FLOOR_COLOR_LIGHT = (210, 180, 140)
FLOOR_COLOR_DARK = (188, 158, 125)