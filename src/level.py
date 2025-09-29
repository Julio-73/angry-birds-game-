"""
Clase Level - Representa un nivel del juego
"""
import random
from pig import Pig
from obstacle import Obstacle, Platform
from config import *

class Level:
    def __init__(self, level_number):
        """Inicializa un nivel"""
        self.level_number = level_number
        self.pigs = []
        self.obstacles = []
        self.platforms = []
        self.completed = False
        
    def load(self, space):
        """Carga el nivel en el espacio físico"""
        if self.level_number == 1:
            self.load_level_1(space)
        elif self.level_number == 2:
            self.load_level_2(space)
        elif self.level_number == 3:
            self.load_level_3(space)
        elif self.level_number == 4:
            self.load_level_4(space)
        else:
            self.load_level_1(space)  # Default
    
    def load_level_1(self, space):
        """Carga el nivel 1 - Estructura simple"""
        # Cerdo en el centro
        pig = Pig(space, 800, GROUND_Y - 15, "normal")
        self.pigs.append(pig)
        
        # Estructura simple de madera
        # Base
        base = Obstacle(space, 800, GROUND_Y - 30, 120, 20, "wood")
        self.obstacles.append(base)
        
        # Paredes laterales
        left_wall = Obstacle(space, 740, GROUND_Y - 80, 20, 100, "wood")
        right_wall = Obstacle(space, 860, GROUND_Y - 80, 20, 100, "wood")
        self.obstacles.extend([left_wall, right_wall])
        
        # Techo
        roof = Obstacle(space, 800, GROUND_Y - 130, 120, 20, "wood")
        self.obstacles.append(roof)
    
    def load_level_2(self, space):
        """Carga el nivel 2 - Estructura más compleja"""
        # Dos cerdos
        pig1 = Pig(space, 750, GROUND_Y - 15, "normal")
        pig2 = Pig(space, 850, GROUND_Y - 15, "small")
        self.pigs.extend([pig1, pig2])
        
        # Estructura con múltiples materiales
        # Base de piedra
        base = Obstacle(space, 800, GROUND_Y - 30, 200, 20, "stone")
        self.obstacles.append(base)
        
        # Columnas de madera
        for x in [720, 800, 880]:
            column = Obstacle(space, x, GROUND_Y - 80, 20, 100, "wood")
            self.obstacles.append(column)
        
        # Techo de hielo
        roof = Obstacle(space, 800, GROUND_Y - 130, 200, 15, "ice")
        self.obstacles.append(roof)
        
        # Cerdo en el techo
        roof_pig = Pig(space, 800, GROUND_Y - 160, "small")
        self.pigs.append(roof_pig)
    
    def load_level_3(self, space):
        """Carga el nivel 3 - Torre alta"""
        # Cerdos en diferentes alturas
        pig1 = Pig(space, 800, GROUND_Y - 15, "large")
        pig2 = Pig(space, 800, GROUND_Y - 100, "normal")
        pig3 = Pig(space, 800, GROUND_Y - 200, "small")
        self.pigs.extend([pig1, pig2, pig3])
        
        # Torre de madera
        # Base
        base = Obstacle(space, 800, GROUND_Y - 30, 80, 20, "wood")
        self.obstacles.append(base)
        
        # Niveles de la torre
        for i in range(4):
            y = GROUND_Y - 60 - i * 50
            level_platform = Obstacle(space, 800, y, 80, 20, "wood")
            self.obstacles.append(level_platform)
            
            # Columnas
            if i < 3:
                left_column = Obstacle(space, 760, y - 25, 20, 50, "wood")
                right_column = Obstacle(space, 840, y - 25, 20, 50, "wood")
                self.obstacles.extend([left_column, right_column])
        
        # Techo
        roof = Obstacle(space, 800, GROUND_Y - 260, 100, 20, "stone")
        self.obstacles.append(roof)
    
    def load_level_4(self, space):
        """Carga el nivel 4 - Estructura compleja mixta"""
        # Múltiples cerdos
        pigs_positions = [
            (700, GROUND_Y - 15, "normal"),
            (800, GROUND_Y - 15, "large"),
            (900, GROUND_Y - 15, "normal"),
            (750, GROUND_Y - 80, "small"),
            (850, GROUND_Y - 80, "small"),
            (800, GROUND_Y - 150, "normal")
        ]
        
        for x, y, size in pigs_positions:
            pig = Pig(space, x, y, size)
            self.pigs.append(pig)
        
        # Estructura compleja
        # Base de piedra
        base = Obstacle(space, 800, GROUND_Y - 30, 300, 20, "stone")
        self.obstacles.append(base)
        
        # Columnas de diferentes materiales
        materials = ["wood", "stone", "ice", "wood", "stone"]
        for i, material in enumerate(materials):
            x = 600 + i * 50
            column = Obstacle(space, x, GROUND_Y - 80, 20, 100, material)
            self.obstacles.append(column)
        
        # Nivel superior
        upper_platform = Obstacle(space, 750, GROUND_Y - 130, 100, 20, "wood")
        self.obstacles.append(upper_platform)
        
        # Estructura de hielo en la parte superior
        ice_structure = Obstacle(space, 850, GROUND_Y - 180, 80, 20, "ice")
        self.obstacles.append(ice_structure)
        
        # Plataformas estáticas adicionales
        platform1 = Platform(space, 650, GROUND_Y - 200, 100, 20)
        platform2 = Platform(space, 950, GROUND_Y - 200, 100, 20)
        self.platforms.extend([platform1, platform2])
    
    def update(self):
        """Actualiza el estado del nivel"""
        # Verificar si todos los cerdos han sido eliminados
        if len(self.pigs) == 0:
            self.completed = True
        
        # Limpiar objetos destruidos
        self.pigs = [pig for pig in self.pigs if not pig.destroyed]
        self.obstacles = [obs for obs in self.obstacles if not obs.destroyed]
    
    def draw(self, screen):
        """Dibuja todos los elementos del nivel"""
        # Dibujar plataformas
        for platform in self.platforms:
            platform.draw(screen)
        
        # Dibujar obstáculos
        for obstacle in self.obstacles:
            obstacle.draw(screen)
        
        # Dibujar cerdos
        for pig in self.pigs:
            pig.draw(screen)
