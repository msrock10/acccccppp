import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

player = pygame.Rect(100, 100, 50, 50)

sprites = []
for i in range(10):
    sprites.append(
        pygame.Rect(
            random.randint(0, WIDTH - 30),
            random.randint(0, HEIGHT - 30),
            30,
            30
        )
    )

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5

    screen.fill((255, 255, 255))

    pygame.draw.rect(screen, (0, 0, 255), player)

    for sprite in sprites:
        pygame.draw.rect(screen, (255, 0, 0), sprite)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()