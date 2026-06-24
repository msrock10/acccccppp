import pygame

pygame.init()

screen = pygame.display.set_mode((600, 400))

CHANGE_COLOR = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR, 2000)

color = (255, 0, 0)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == CHANGE_COLOR:
            if color == (255, 0, 0):
                color = (0, 255, 0)
            else:
                color = (255, 0, 0)

    screen.fill(color)
    pygame.display.update()

pygame.quit()