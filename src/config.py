"""
Configuración del juego
"""

# Configuración de pantalla
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
TITLE = "Angry Birds Game"

# Física
FPS = 60
GRAVITY = (0, 981)  # Gravedad hacia abajo

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
LIGHT_BLUE = (135, 206, 235)
DARK_GREEN = (34, 139, 34)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)

# Posiciones
SLINGSHOT_X = 200
SLINGSHOT_Y = 400
GROUND_Y = 700

# Configuración de pájaros
MAX_BIRDS_PER_LEVEL = 5
BIRD_RADIUS = 15
BIRD_MASS = 1

# Configuración de cerdos
PIG_RADIUS = 12
PIG_MASS = 0.8

# Configuración de obstáculos
WOOD_THICKNESS = 20
STONE_THICKNESS = 25
ICE_THICKNESS = 15

# Puntuación
POINTS_PIG = 1000
POINTS_WOOD = 50
POINTS_STONE = 100
POINTS_ICE = 75

# Configuración de niveles
MAX_LEVELS = 4
