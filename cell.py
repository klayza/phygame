import pygame
from enum import Enum, auto
from globals import *


class CellState(Enum):
    DEAD = auto()
    ALIVE = auto()
    EMPTY = auto()
    FOOD = auto()

class Cell:
    MAX_ENERGY = CELL_MAX_E

    def __init__(self, x, y, initial_energy=0):
        self.x = x
        self.y = y

        self.e = initial_energy
        self.species = 1
        self.color = "green"
        self.state = CellState.ALIVE if initial_energy > 0 else CellState.EMPTY


    def absorb_energy(self, amount):
        self.e += amount
        if self.e > 0:
            self.state = CellState.ALIVE

    def die(self):
        self.lose_energy(self.MAX_ENERGY)


    def lose_energy(self, amount):
        self.e = max(0, self.e - amount)
        if self.e == 0:
            self.state = CellState.DEAD
        

    def draw(self, surface, rect):
        # color = (237, 200, 0)
        # pygame.draw.rect(surface, color, rect)
        # return
        color = "black"
        if self.state == CellState.ALIVE:
            color = (200, 200, 0)
            e_ratio = self.e / self.MAX_ENERGY

            if self.color == "green":
                red = int(255 * (1 - e_ratio))
                green = 200
                blue = 0    
                red = max(0, min(255, red))
                color = (red, green, blue)

            elif self.color == "blue":
                # red = 0
                # green = 200
                # blue = int(255 * (1 - e_ratio))   
                # blue = max(100, min(255, blue))
                color = (0, 0, 200)
                print(color)
        elif self.state == CellState.DEAD:
            color = (50, 50, 50)
        elif self.state == CellState.FOOD:
            color = "yellow"


        pygame.draw.rect(surface, color, rect)
