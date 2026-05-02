import pygame

pygame.init()

screen = pygame.display.set_mode((1000, 600)) # flags=pygame.NOFRAME
pygame.display.set_caption("I want beer")

running = True

while running:
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()

    