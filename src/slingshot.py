"""
Clase Slingshot - Representa la resortera
"""
import pygame
import math
from config import *

class Slingshot:
    def __init__(self, x, y):
        """Inicializa la resortera"""
        self.x = x
        self.y = y
        self.bird = None
        self.dragging = False
        self.drag_start = None
        self.drag_current = None
        self.max_pull_distance = 150
        
    def set_bird(self, bird):
        """Establece el pájaro en la resortera"""
        self.bird = bird
        if self.bird:
            self.bird.body.position = self.x, self.y
            self.bird.body.velocity = (0, 0)
    
    def start_drag(self, mouse_pos):
        """Inicia el arrastre del pájaro"""
        if self.bird and not self.bird.launched:
            self.dragging = True
            self.drag_start = mouse_pos
            self.drag_current = mouse_pos
    
    def update_drag(self, mouse_pos):
        """Actualiza la posición del arrastre"""
        if self.dragging and self.bird:
            self.drag_current = mouse_pos
            
            # Calcular distancia desde el punto de inicio
            dx = mouse_pos[0] - self.x
            dy = mouse_pos[1] - self.y
            distance = math.sqrt(dx*dx + dy*dy)
            
            # Limitar la distancia máxima
            if distance > self.max_pull_distance:
                angle = math.atan2(dy, dx)
                self.drag_current = (
                    self.x + math.cos(angle) * self.max_pull_distance,
                    self.y + math.sin(angle) * self.max_pull_distance
                )
            
            # Actualizar posición del pájaro
            self.bird.body.position = self.drag_current
    
    def release(self):
        """Libera el pájaro y lo lanza"""
        if self.dragging and self.bird:
            self.dragging = False
            
            # Calcular velocidad basada en la distancia y dirección
            dx = self.drag_start[0] - self.drag_current[0]
            dy = self.drag_start[1] - self.drag_current[1]
            
            # Factor de potencia
            power = min(math.sqrt(dx*dx + dy*dy) / 10, 20)
            
            # Lanzar pájaro
            velocity = (dx * power, dy * power)
            self.bird.launch(velocity)
            
            # Resetear valores
            self.drag_start = None
            self.drag_current = None
    
    def draw(self, screen):
        """Dibuja la resortera"""
        # Postes de la resortera
        post_height = 80
        left_post_x = self.x - 20
        right_post_x = self.x + 20
        
        # Poste izquierdo
        pygame.draw.rect(screen, BROWN, 
                        (left_post_x - 5, self.y - post_height, 10, post_height))
        
        # Poste derecho
        pygame.draw.rect(screen, BROWN, 
                        (right_post_x - 5, self.y - post_height, 10, post_height))
        
        # Base
        pygame.draw.rect(screen, BROWN, 
                        (left_post_x - 5, self.y - 10, right_post_x - left_post_x + 10, 20))
        
        # Dibujar banda elástica si hay pájaro
        if self.bird and not self.bird.launched:
            bird_pos = self.bird.body.position
            
            # Banda izquierda
            pygame.draw.line(screen, BLACK, 
                           (left_post_x, self.y - post_height + 10), 
                           bird_pos, 3)
            
            # Banda derecha
            pygame.draw.line(screen, BLACK, 
                           (right_post_x, self.y - post_height + 10), 
                           bird_pos, 3)
        
        # Dibujar indicador de potencia si está arrastrando
        if self.dragging and self.drag_start and self.drag_current:
            # Calcular distancia
            dx = self.drag_start[0] - self.drag_current[0]
            dy = self.drag_start[1] - self.drag_current[1]
            distance = math.sqrt(dx*dx + dy*dy)
            
            # Dibujar línea de trayectoria
            if distance > 10:
                # Calcular velocidad proyectada
                power = min(distance / 10, 20)
                velocity = (dx * power, dy * power)
                
                # Dibujar puntos de trayectoria
                for i in range(1, 6):
                    t = i * 0.1
                    x = self.drag_current[0] + velocity[0] * t
                    y = self.drag_current[1] + velocity[1] * t + 0.5 * 981 * t * t
                    
                    if 0 <= x <= SCREEN_WIDTH and 0 <= y <= SCREEN_HEIGHT:
                        pygame.draw.circle(screen, WHITE, (int(x), int(y)), 2)
