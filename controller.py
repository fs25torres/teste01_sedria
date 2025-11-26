import pygame

class Controller:
    def __init__(self):
        self.move_left  = False
        self.move_right = False
        self.attack     = False
        self.jump       = False
        self.kill       = False

        # para comandos escritos (próximo upgrade)
        self.typed_text = ""
        self.secret_word = ""

    def update(self):
        keys = pygame.key.get_pressed()

        self.move_left  = keys[pygame.K_a] or keys[pygame.K_LEFT]
        self.move_right = keys[pygame.K_d] or keys[pygame.K_RIGHT]
        self.attack     = keys[pygame.K_x]
        self.jump       = keys[pygame.K_SPACE]
        self.kill       = keys[pygame.K_k]
