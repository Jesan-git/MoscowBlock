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

screen = pygame.display.set_mode((500,650))
pygame.display.set_caption("Python Tetris")

clock = pygame.time.Clock()
game = Game()

normal_fall_interval = 500  # ms entre caídas normales
fast_fall_interval = 25     # ms entre caídas al mantener DOWN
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
            if event.key == pygame.K_LEFT and game.game_over == False:
                game.move_left()
            if event.key == pygame.K_RIGHT and game.game_over == False:
                game.move_right()
            if event.key == pygame.K_UP and game.game_over == False:
                game.rotate()

    keys = pygame.key.get_pressed()
    current_time = pygame.time.get_ticks()
    interval = fast_fall_interval if keys[pygame.K_DOWN] else normal_fall_interval

    if current_time - last_fall_time >= interval and game.game_over == False:
        game.move_down()
        last_fall_time = current_time

    # Draw the game screen
    screen.fill(Colors.dark_blue)
    screen.blit(score_surface, (346, 20, 50, 50))
    screen.blit(next_surface, (346, 180 , 50, 50))
    if game.game_over == True:
        screen.blit(game_over_surface, (320, 450, 50, 50))
    pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
    pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)
    game.draw(screen)

    pygame.display.update()
    clock.tick(60)
