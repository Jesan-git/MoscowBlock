import sys
import pygame
from grid import Grid
from blocks import *
from game import Game

pygame.init()
dark_blue = (44, 44, 127)

screen = pygame.display.set_mode((300, 600))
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
    screen.fill(dark_blue)
    game.draw(screen)

    pygame.display.update()
    clock.tick(60)
