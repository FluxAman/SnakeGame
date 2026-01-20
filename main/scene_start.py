from config import *
import myPygameWorkflow
import pygame

class SceneStart(myPygameWorkflow.presets.Scene):
    def start(self):
        font = pygame.font.Font(None, 64)
        icon = pygame.Surface((64, 64))
        icon.fill('#ffffff')
        icon.blit(font.render('S', True, '#000000'), icon.get_rect(center=(32, 32)))

        pygame.display.set_icon(icon)
        pygame.display.set_caption("Snake Game - DuskyElf")
        
        # Store selected difficulty
        self.selected_difficulty = None
        
        StartTitle(self, 1)
        SubTitle(self, 2)
        
        # Create difficulty buttons
        self.easy_button = DifficultyButton(self, 3)
        self.easy_button.init_button('Easy', WIN_HEI/2 - 80)
        
        self.medium_button = DifficultyButton(self, 4)
        self.medium_button.init_button('Medium', WIN_HEI/2)
        
        self.hard_button = DifficultyButton(self, 5)
        self.hard_button.init_button('Hard', WIN_HEI/2 + 80)
    
    def update(self):
        pass

class StartTitle(myPygameWorkflow.presets.Sprite):
    def start(self):
        self.font = pygame.font.Font(None, TITLE_SIZE)
        self.image = self.font.render('Snake Game', True, TITLE_COLOR)
        self.rect = self.image.get_rect(center=(WIN_WID/2, 150))

class SubTitle(myPygameWorkflow.presets.Sprite):
    def start(self):
        self.font = pygame.font.Font(None, 40)
        self.image = self.font.render('Select Difficulty', True, '#aaaaaa')
        self.rect = self.image.get_rect(center=(WIN_WID/2, 250))

class DifficultyButton(myPygameWorkflow.presets.Sprite):
    def start(self):
        self.difficulty = ''
        self.y_pos = 0
        self.clicked = False
        self.hovering = False
    
    def init_button(self, difficulty, y_pos):
        self.difficulty = difficulty
        self.y_pos = y_pos
        
        self.font = pygame.font.Font(None, 36)
        self.image = pygame.Surface(DIFFICULTY_BUTTON_SIZE, pygame.SRCALPHA)
        self.image.fill(DIFFICULTY_BUTTON_COLOR)
        self.text = self.font.render(self.difficulty, True, DIFFICULTY_BUTTON_TEXT_COLOR)
        self.text_rect = self.text.get_rect(center=DIFFICULTY_BUTTON_SIZE/2)
        self.image.blit(self.text, self.text_rect)
        self.rect = self.image.get_rect(center=(WIN_WID/2, self.y_pos))
    
    def update(self):
        if not self.difficulty:  # Skip if not initialized
            return
            
        # Check hover state
        is_hovering = self.rect.collidepoint(*pygame.mouse.get_pos())
        
        # Update button appearance on hover
        if is_hovering != self.hovering:
            self.hovering = is_hovering
            color = DIFFICULTY_BUTTON_HOVER_COLOR if self.hovering else DIFFICULTY_BUTTON_COLOR
            self.image.fill(color)
            self.image.blit(self.text, self.text_rect)
        
        # Handle clicks
        if self.hovering:
            if pygame.mouse.get_pressed()[0]:
                self.clicked = True
            else:
                if self.clicked:
                    self.clicked = False
                    self.scene.selected_difficulty = self.difficulty
                    self.scene.running = False
