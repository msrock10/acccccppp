import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    pygame.draw.circle(screen, (255, 0, 0), (200, 200), 50)
    pygame.draw.rect(screen, (0, 255, 0), (350, 150, 100, 100))
    pygame.draw.line(screen, (0, 0, 255), (0, 0), (800, 600), 5)

    pygame.display.update()

pygame.quit()