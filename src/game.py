"""
Clase Game - Controlador principal del juego
"""
import pygame
import pymunk
import pymunk.pygame_util
from config import *
from bird import Bird
from slingshot import Slingshot
from level import Level

class Game:
    def __init__(self):
        """Inicializa el juego"""
        pygame.init()
        
        # Crear ventana
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        
        # Espacio físico
        self.space = pymunk.Space()
        self.space.gravity = GRAVITY
        
        # Opciones de debug (opcional)
        self.draw_options = pymunk.pygame_util.DrawOptions(self.screen)
        
        # Estado del juego
        self.running = True
        self.current_level = 1
        self.score = 0
        self.birds_remaining = MAX_BIRDS_PER_LEVEL
        
        # Resortera
        self.slingshot = Slingshot(SLINGSHOT_X, SLINGSHOT_Y)
        
        # Nivel actual
        self.level = None
        self.load_level(self.current_level)
        
        # Pájaro actual
        self.current_bird = None
        self.load_next_bird()
        
        # Fuente para texto
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        # Crear suelo estático
        self.create_ground()
        
        # Estados del juego
        self.game_state = "playing"  # playing, level_complete, game_over
        self.wait_timer = 0
        
    def create_ground(self):
        """Crea el suelo estático"""
        ground_body = pymunk.Body(body_type=pymunk.Body.STATIC)
        ground_body.position = (SCREEN_WIDTH // 2, GROUND_Y)
        ground_shape = pymunk.Segment(ground_body, 
                                      (-SCREEN_WIDTH, 0), 
                                      (SCREEN_WIDTH, 0), 5)
        ground_shape.friction = 0.9
        self.space.add(ground_body, ground_shape)
    
    def load_level(self, level_number):
        """Carga un nivel específico"""
        # Limpiar nivel anterior si existe
        if self.level:
            for pig in self.level.pigs:
                pig.remove_from_space()
            for obstacle in self.level.obstacles:
                obstacle.remove_from_space()
        
        # Crear nuevo nivel
        self.level = Level(level_number)
        self.level.load(self.space)
        self.birds_remaining = MAX_BIRDS_PER_LEVEL
        
    def load_next_bird(self):
        """Carga el siguiente pájaro en la resortera"""
        if self.birds_remaining > 0:
            # Alternar entre tipos de pájaros
            bird_types = ["red", "blue", "yellow"]
            bird_type = bird_types[self.birds_remaining % 3]
            
            self.current_bird = Bird(self.space, SLINGSHOT_X, SLINGSHOT_Y, bird_type)
            self.slingshot.set_bird(self.current_bird)
            self.birds_remaining -= 1
        else:
            self.current_bird = None
    
    def handle_events(self):
        """Maneja los eventos de entrada"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Click izquierdo
                    if self.game_state == "playing":
                        self.slingshot.start_drag(event.pos)
                    elif self.game_state == "level_complete":
                        # Avanzar al siguiente nivel
                        self.next_level()
                    elif self.game_state == "game_over":
                        # Reiniciar juego
                        self.restart_game()
                        
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if self.game_state == "playing":
                        self.slingshot.release()
                        
            elif event.type == pygame.MOUSEMOTION:
                if self.game_state == "playing":
                    self.slingshot.update_drag(event.pos)
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Tecla de debug para pasar nivel
                    self.level.completed = True
                elif event.key == pygame.K_r:
                    # Reiniciar nivel
                    self.restart_level()
    
    def update(self):
        """Actualiza la lógica del juego"""
        if self.game_state == "playing":
            # Actualizar física
            self.space.step(1/FPS)
            
            # Actualizar nivel
            self.level.update()
            
            # Verificar si el pájaro actual se detuvo
            if self.current_bird and self.current_bird.launched:
                if self.current_bird.is_stopped():
                    self.wait_timer += 1
                    
                    # Esperar un momento antes de cargar el siguiente pájaro
                    if self.wait_timer > FPS * 2:  # 2 segundos
                        self.current_bird.remove_from_space()
                        self.load_next_bird()
                        self.wait_timer = 0
            
            # Calcular puntuación
            pigs_destroyed = MAX_BIRDS_PER_LEVEL - len(self.level.pigs)
            self.score = pigs_destroyed * POINTS_PIG
            
            # Verificar victoria
            if self.level.completed:
                self.game_state = "level_complete"
                # Bonus por pájaros no usados
                self.score += (self.birds_remaining + 1) * 100
            
            # Verificar derrota
            elif self.current_bird is None and self.birds_remaining == 0:
                if len(self.level.pigs) > 0:
                    self.game_state = "game_over"
    
    def draw(self):
        """Dibuja todo en la pantalla"""
        # Fondo
        self.screen.fill(LIGHT_BLUE)
        
        # Suelo
        pygame.draw.rect(self.screen, DARK_GREEN, 
                        (0, GROUND_Y, SCREEN_WIDTH, SCREEN_HEIGHT - GROUND_Y))
        
        # Dibujar elementos del nivel
        self.level.draw(self.screen)
        
        # Dibujar resortera
        self.slingshot.draw(self.screen)
        
        # Dibujar pájaro actual
        if self.current_bird:
            self.current_bird.draw(self.screen)
        
        # UI - Información del juego
        self.draw_ui()
        
        # Dibujar mensajes según el estado
        if self.game_state == "level_complete":
            self.draw_level_complete()
        elif self.game_state == "game_over":
            self.draw_game_over()
        
        # Actualizar pantalla
        pygame.display.flip()
    
    def draw_ui(self):
        """Dibuja la interfaz de usuario"""
        # Panel superior
        panel_height = 60
        pygame.draw.rect(self.screen, (50, 50, 50), (0, 0, SCREEN_WIDTH, panel_height))
        
        # Nivel
        level_text = self.font_medium.render(f"Nivel: {self.current_level}", True, WHITE)
        self.screen.blit(level_text, (20, 15))
        
        # Puntuación
        score_text = self.font_medium.render(f"Puntos: {self.score}", True, YELLOW)
        self.screen.blit(score_text, (SCREEN_WIDTH // 2 - 100, 15))
        
        # Pájaros restantes
        birds_text = self.font_medium.render(f"Pájaros: {self.birds_remaining + 1}", True, WHITE)
        self.screen.blit(birds_text, (SCREEN_WIDTH - 200, 15))
        
        # Iconos de pájaros restantes
        bird_icon_x = SCREEN_WIDTH - 180
        for i in range(self.birds_remaining + 1):
            if i < 5:  # Máximo 5 iconos
                pygame.draw.circle(self.screen, RED, 
                                 (bird_icon_x + i * 30, 80), 8)
    
    def draw_level_complete(self):
        """Dibuja el mensaje de nivel completado"""
        # Fondo semi-transparente
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Mensaje
        title = self.font_large.render("¡NIVEL COMPLETADO!", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        self.screen.blit(title, title_rect)
        
        # Puntuación
        score_msg = self.font_medium.render(f"Puntuación: {self.score}", True, WHITE)
        score_rect = score_msg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score_msg, score_rect)
        
        # Instrucciones
        continue_msg = self.font_small.render("Click para continuar", True, WHITE)
        continue_rect = continue_msg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        self.screen.blit(continue_msg, continue_rect)
    
    def draw_game_over(self):
        """Dibuja el mensaje de game over"""
        # Fondo semi-transparente
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Mensaje
        title = self.font_large.render("GAME OVER", True, RED)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        self.screen.blit(title, title_rect)
        
        # Mensaje secundario
        msg = self.font_medium.render("¡Los cerdos ganaron!", True, WHITE)
        msg_rect = msg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
        self.screen.blit(msg, msg_rect)
        
        # Puntuación final
        score_msg = self.font_medium.render(f"Puntuación: {self.score}", True, WHITE)
        score_rect = score_msg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
        self.screen.blit(score_msg, score_rect)
        
        # Instrucciones
        restart_msg = self.font_small.render("Click para reiniciar", True, WHITE)
        restart_rect = restart_msg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 120))
        self.screen.blit(restart_msg, restart_rect)
    
    def next_level(self):
        """Avanza al siguiente nivel"""
        self.current_level += 1
        if self.current_level > 4:  # Máximo 4 niveles
            self.current_level = 1  # Volver al inicio
        self.load_level(self.current_level)
        self.load_next_bird()
        self.game_state = "playing"
    
    def restart_level(self):
        """Reinicia el nivel actual"""
        self.load_level(self.current_level)
        self.load_next_bird()
        self.game_state = "playing"
        self.wait_timer = 0
    
    def restart_game(self):
        """Reinicia el juego desde el nivel 1"""
        self.current_level = 1
        self.score = 0
        self.load_level(self.current_level)
        self.load_next_bird()
        self.game_state = "playing"
        self.wait_timer = 0
    
    def run(self):
        """Loop principal del juego"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
