import sys
import pygame
from grid import Grid
from blocks import *
from game import Game
from colors import Colors

pygame.init()

title_font = pygame.font.Font(None, 40)
score_surface = title_font.render("Puntaje", True, Colors.white)
next_surface = title_font.render("Siguiente", True, Colors.white)
game_over_surface = title_font.render("GameOver", True, Colors.white)

score_rect = pygame.Rect(320, 55, 170, 60)
next_rect = pygame.Rect(320, 215, 170, 180)

screen = pygame.display.set_mode((500, 650))
pygame.display.set_caption("Python Tetris")

clock = pygame.time.Clock()
game = Game()

normal_fall_interval = 500  #""" como se deben poner los fuckin comentarios """
fast_fall_interval = 25     #o asi
last_fall_time = pygame.time.get_ticks()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if game.game_over == True:
                game.game_over = False
                game.reset()
                last_fall_time = pygame.time.get_ticks()
            elif event.key == pygame.K_LEFT:
                game.move_left()
            elif event.key == pygame.K_RIGHT:
                game.move_right()
            elif event.key == pygame.K_UP:
                game.rotate()

    keys = pygame.key.get_pressed()
    current_time = pygame.time.get_ticks()
    interval = fast_fall_interval if keys[pygame.K_DOWN] else normal_fall_interval

    if current_time - last_fall_time >= interval and game.game_over == False:
        game.move_down()
        if keys[pygame.K_DOWN]:
            game.update_score(0, 1)
        last_fall_time = current_time

    # Draw the game screen
    score_value_surface = title_font.render(str(game.score), True, Colors.white)
    screen.fill(Colors.dark_blue)
    screen.blit(score_surface, (346, 20, 50, 50))
    screen.blit(next_surface, (346, 180, 50, 50))
    if game.game_over == True:
        screen.blit(game_over_surface, (320, 450, 50, 50))
    pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
    screen.blit(
        score_value_surface,
        score_value_surface.get_rect(centerx=score_rect.centerx, centery=score_rect.centery),
    )
    pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)
    game.draw(screen)
    pygame.display.update()
    clock.tick(60)