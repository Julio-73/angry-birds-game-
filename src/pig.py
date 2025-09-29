"""
Clase Pig - Representa un cerdo en el juego
"""
import pygame
import pymunk
from config import *

class Pig:
    def __init__(self, space, x, y, size="normal"):
        """Inicializa un cerdo"""
        self.space = space
        self.size = size
        self.destroyed = False
        
        # Configurar tamaño según tipo
        if size == "small":
            self.radius = PIG_RADIUS - 3
            self.mass = PIG_MASS * 0.7
            self.health = 1
        elif size == "large":
            self.radius = PIG_RADIUS + 5
            self.mass = PIG_MASS * 1.5
            self.health = 3
        else:  # normal
            self.radius = PIG_RADIUS
            self.mass = PIG_MASS
            self.health = 2
        
        # Crear cuerpo físico
        self.body = pymunk.Body(self.mass, pymunk.moment_for_circle(self.mass, 0, self.radius))
        self.body.position = x, y
        
        # Crear forma
        self.shape = pymunk.Circle(self.body, self.radius)
        self.shape.friction = 0.8
        self.shape.elasticity = 0.1
        
        # Agregar al espacio físico
        self.space.add(self.body, self.shape)
        
        # Configurar color según salud
        self.update_color()
        
    def update_color(self):
        """Actualiza el color según la salud restante"""
        if self.health == 3:
            self.color = (0, 255, 0)  # Verde
        elif self.health == 2:
            self.color = (255, 255, 0)  # Amarillo
        elif self.health == 1:
            self.color = (255, 165, 0)  # Naranja
        else:
            self.color = (255, 0, 0)  # Rojo
    
    def take_damage(self, damage=1):
        """Reduce la salud del cerdo"""
        self.health -= damage
        if self.health <= 0:
            self.destroy()
        else:
            self.update_color()
    
    def destroy(self):
        """Destruye el cerdo"""
        if not self.destroyed:
            self.destroyed = True
            self.remove_from_space()
    
    def draw(self, screen):
        """Dibuja el cerdo en la pantalla"""
        if not self.destroyed:
            pos = int(self.body.position.x), int(self.body.position.y)
            
            # Cuerpo principal
            pygame.draw.circle(screen, self.color, pos, self.radius)
            pygame.draw.circle(screen, BLACK, pos, self.radius, 2)
            
            # Ojos
            eye_offset = self.radius // 2
            left_eye = (pos[0] - eye_offset, pos[1] - eye_offset)
            right_eye = (pos[0] + eye_offset, pos[1] - eye_offset)
            
            pygame.draw.circle(screen, WHITE, left_eye, 3)
            pygame.draw.circle(screen, WHITE, right_eye, 3)
            pygame.draw.circle(screen, BLACK, left_eye, 1)
            pygame.draw.circle(screen, BLACK, right_eye, 1)
            
            # Nariz
            nose_pos = (pos[0], pos[1] + 2)
            pygame.draw.circle(screen, (255, 192, 203), nose_pos, 2)
            
            # Orejas
            ear_offset = self.radius
            left_ear = (pos[0] - ear_offset, pos[1] - ear_offset)
            right_ear = (pos[0] + ear_offset, pos[1] - ear_offset)
            
            pygame.draw.circle(screen, self.color, left_ear, self.radius // 2)
            pygame.draw.circle(screen, self.color, right_ear, self.radius // 2)
    
    def remove_from_space(self):
        """Remueve el cerdo del espacio físico"""
        self.space.remove(self.body, self.shape)
