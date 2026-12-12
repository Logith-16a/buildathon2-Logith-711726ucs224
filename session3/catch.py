import random

import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()

paddle = pygame.Rect(350, 550, 100, 20)
ball = pygame.Rect(random.randint(0, WIDTH - 30), 0, 100, 100)
ball_speed = 5

score = 0
missed = 0
font = pygame.font.SysFont(None, 40)

running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # UPDATE
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.x -= 30
    if keys[pygame.K_RIGHT]:
        paddle.x += 30
    paddle.clamp_ip(screen.get_rect())

    ball.y += ball_speed

    if paddle.colliderect(ball):
        score += 10
        ball_speed += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)

    if ball.top > HEIGHT:
        missed += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)

    # DRAW
    screen.fill((10, 10, 25))
    pygame.draw.rect(screen, (0,255,0), paddle, border_radius=1000)
    pygame.draw.ellipse(screen, (255,0,0), ball)
    screen.blit(font.render(f"Score: {score}   Missed: {missed}", True, (255, 255, 255)), (10, 10))
    pygame.display.flip()
    clock.tick(30)

pygame.quit()