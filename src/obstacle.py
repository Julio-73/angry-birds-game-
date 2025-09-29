"""
Clase Obstacle - Representa obstáculos en el juego
"""
import pygame
import pymunk
from config import *

class Obstacle:
    def __init__(self, space, x, y, width, height, obstacle_type="wood"):
        """Inicializa un obstáculo"""
        self.space = space
        self.obstacle_type = obstacle_type
        self.width = width
        self.height = height
        self.destroyed = False
        
        # Configurar propiedades según tipo
        self.setup_obstacle_type()
        
        # Crear cuerpo físico
        mass = self.density * (width * height) / 10000
        self.body = pymunk.Body(mass, pymunk.moment_for_box(mass, (width, height)))
        self.body.position = x, y
        
        # Crear forma rectangular
        self.shape = pymunk.Poly.create_box(self.body, (width, height))
        self.shape.friction = self.friction
        self.shape.elasticity = self.elasticity
        
        # Agregar al espacio físico
        self.space.add(self.body, self.shape)
        
    def setup_obstacle_type(self):
        """Configura las propiedades según el tipo de obstáculo"""
        if self.obstacle_type == "wood":
            self.color = BROWN
            self.density = 0.7
            self.friction = 0.6
            self.elasticity = 0.3
            self.health = 2
            self.points = POINTS_WOOD
        elif self.obstacle_type == "stone":
            self.color = GRAY
            self.density = 1.5
            self.friction = 0.8
            self.elasticity = 0.1
            self.health = 4
            self.points = POINTS_STONE
        elif self.obstacle_type == "ice":
            self.color = (200, 230, 255)
            self.density = 0.3
            self.friction = 0.1
            self.elasticity = 0.8
            self.health = 1
            self.points = POINTS_ICE
        else:
            # Default wood
            self.color = BROWN
            self.density = 0.7
            self.friction = 0.6
            self.elasticity = 0.3
            self.health = 2
            self.points = POINTS_WOOD
    
    def take_damage(self, damage=1):
        """Reduce la salud del obstáculo"""
        self.health -= damage
        if self.health <= 0:
            self.destroy()
        else:
            # Cambiar color para mostrar daño
            if self.health == 1:
                self.color = (self.color[0] // 2, self.color[1] // 2, self.color[2] // 2)
    
    def destroy(self):
        """Destruye el obstáculo"""
        if not self.destroyed:
            self.destroyed = True
            self.remove_from_space()
    
    def draw(self, screen):
        """Dibuja el obstáculo en la pantalla"""
        if not self.destroyed:
            # Obtener posición y ángulo
            pos = self.body.position
            angle = self.body.angle
            
            # Crear rectángulo rotado
            rect = pygame.Rect(0, 0, self.width, self.height)
            rect.center = pos
            
            # Crear superficie para rotación
            surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            pygame.draw.rect(surface, self.color, rect)
            pygame.draw.rect(surface, BLACK, rect, 2)
            
            # Rotar superficie
            rotated_surface = pygame.transform.rotate(surface, -angle * 180 / 3.14159)
            
            # Dibujar en pantalla
            rect = rotated_surface.get_rect(center=pos)
            screen.blit(rotated_surface, rect)
    
    def remove_from_space(self):
        """Remueve el obstáculo del espacio físico"""
        self.space.remove(self.body, self.shape)

class Platform(Obstacle):
    """Plataforma estática que no se puede destruir"""
    def __init__(self, space, x, y, width, height):
        super().__init__(space, x, y, width, height, "stone")
        # Hacer estática
        self.body.body_type = pymunk.Body.STATIC
        self.health = float('inf')  # Indestructible
    
    def take_damage(self, damage=1):
        """Las plataformas no pueden recibir daño"""
        pass
    
    def destroy(self):
        """Las plataformas no pueden ser destruidas"""
        pass
