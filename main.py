import pygame
from player import Sedria
from controller import Controller

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Teste da Sédria")

clock = pygame.time.Clock()
controller = Controller()

# GRUPO DE SPRITES
x = -200
y = 100
sedria = Sedria((WIDTH // 2 + x, HEIGHT // 2 + y))
all_sprites = pygame.sprite.Group(sedria)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    controller.update()
    all_sprites.update(controller)

    screen.fill((20, 20, 20))
    all_sprites.draw(screen)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
