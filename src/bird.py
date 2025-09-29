"""
Clase Bird - Representa un pájaro en el juego
"""
import pygame
import pymunk
from config import *

class Bird:
    def __init__(self, space, x, y, bird_type="red"):
        """Inicializa un pájaro"""
        self.space = space
        self.bird_type = bird_type
        self.launched = False
        self.start_time = None
        
        # Crear cuerpo físico
        self.body = pymunk.Body(BIRD_MASS, pymunk.moment_for_circle(BIRD_MASS, 0, BIRD_RADIUS))
        self.body.position = x, y
        
        # Crear forma
        self.shape = pymunk.Circle(self.body, BIRD_RADIUS)
        self.shape.friction = 0.7
        self.shape.elasticity = 0.3
        
        # Agregar al espacio físico
        self.space.add(self.body, self.shape)
        
        # Configurar colores según tipo
        self.setup_bird_type()
        
        # Trail para efecto visual
        self.trail = []
        self.max_trail_length = 20
        
    def setup_bird_type(self):
        """Configura las propiedades según el tipo de pájaro"""
        if self.bird_type == "red":
            self.color = RED
            self.special_ability = None
        elif self.bird_type == "blue":
            self.color = BLUE
            self.special_ability = "split"
        elif self.bird_type == "yellow":
            self.color = YELLOW
            self.special_ability = "speed_boost"
        else:
            self.color = RED
            self.special_ability = None
    
    def launch(self, velocity):
        """Lanza el pájaro con una velocidad específica"""
        self.body.velocity = velocity
        self.launched = True
        self.start_time = pygame.time.get_ticks()
    
    def is_stopped(self):
        """Verifica si el pájaro se ha detenido"""
        if not self.launched:
            return False
        
        # Considerar detenido si la velocidad es muy baja
        velocity_magnitude = (self.body.velocity.x ** 2 + self.body.velocity.y ** 2) ** 0.5
        return velocity_magnitude < 50
    
    def update_trail(self):
        """Actualiza el trail del pájaro"""
        if self.launched:
            self.trail.append(self.body.position)
            if len(self.trail) > self.max_trail_length:
                self.trail.pop(0)
    
    def draw(self, screen):
        """Dibuja el pájaro en la pantalla"""
        # Dibujar trail
        if self.launched and len(self.trail) > 1:
            for i in range(len(self.trail) - 1):
                alpha = i / len(self.trail)
                trail_color = (*self.color, int(alpha * 100))
                pygame.draw.line(screen, self.color, 
                               (int(self.trail[i].x), int(self.trail[i].y)),
                               (int(self.trail[i+1].x), int(self.trail[i+1].y)), 3)
        
        # Dibujar pájaro
        pos = int(self.body.position.x), int(self.body.position.y)
        pygame.draw.circle(screen, self.color, pos, BIRD_RADIUS)
        pygame.draw.circle(screen, BLACK, pos, BIRD_RADIUS, 2)
        
        # Dibujar ojo
        eye_offset = 5
        eye_pos = (pos[0] - eye_offset, pos[1] - eye_offset)
        pygame.draw.circle(screen, WHITE, eye_pos, 4)
        pygame.draw.circle(screen, BLACK, eye_pos, 2)
        
        # Dibujar pico
        beak_pos = (pos[0] + BIRD_RADIUS - 3, pos[1])
        pygame.draw.polygon(screen, YELLOW, [
            beak_pos,
            (beak_pos[0] + 8, beak_pos[1] - 2),
            (beak_pos[0] + 8, beak_pos[1] + 2)
        ])
    
    def remove_from_space(self):
        """Remueve el pájaro del espacio físico"""
        self.space.remove(self.body, self.shape)
