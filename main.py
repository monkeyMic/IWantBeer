import pygame

pygame.init()

screen = pygame.display.set_mode((1000, 600)) # flags=pygame.NOFRAME
pygame.display.set_caption("I want beer")
icon = pygame.image.load("images/icon.png")
pygame.display.set_icon(icon)

square = pygame.Surface((20, 40))
square.fill("Red")

myFont = pygame.font.Font("fonts/SSFBreakthrough-Black.ttf", 40)
text_surface = myFont.render("by Igor Zozulya", True, "Green")

running = True

while running:

    # screen.blit(square, (10, 0))

    # pygame.draw.circle(square, "Blue", (10, 7), 5)
    screen.blit(text_surface, (330, 100))

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
    