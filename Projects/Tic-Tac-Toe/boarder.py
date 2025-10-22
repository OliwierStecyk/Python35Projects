import pygame
import sys
import math

from pygame import font

from Projects.CONSTS.consts import WIDTH, HEIGHT, ROWS, COLS, WHITE, BLACK, SQUARE_SIZE, circle_center, circle_radius, \
    BLUE


def draw_board(screen):
    for row in range(ROWS):
        for col in range(COLS):
            color = WHITE if (row + col) % 2 == 0 else BLACK
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
def draw_circle(screen):
    click_count = 0
    pygame.draw.circle(screen, BLUE, circle_center, circle_radius )
    text = font.render(f"Clicks: {click_count}", True, BLACK)
    screen.blit(text, (10, 10))
# TODO Zrobic figury i funkcje zeby liczyly punkty