import random
import pygame
import copy
import math
from cell import Cell, CellState
from globals import *



class Board:
    def __init__(self, screen_w, screen_h, board_size):
        self.board_size = board_size
        self.map = self.create_cell_map()
        self.tile_size = screen_w // self.board_size
        
        # Setup
        self.seed_life()
        self.spawn_food()

    def update(self):
        # Create copy of board to modify
        next_map = copy.deepcopy(self.map)
        # Read the original map and write to next map

        for y, row in enumerate(self.map):
            for x, cell in enumerate(row):
                if cell.state != CellState.ALIVE:
                    continue
                
                # Get the next map's current cell
                next_cell = next_map[y][x]

                alive_neighbors = self.get_neighbors(x, y, CellState.ALIVE)
                empty_neighbors = self.get_neighbors(x, y, CellState.EMPTY)
                dead_neighbors = self.get_neighbors(x, y, CellState.DEAD)
                food_neighbors = self.get_neighbors(x, y, CellState.FOOD)
                non_empty_neighbors = dead_neighbors + alive_neighbors
                

                ### Rules ###


                # SPLIT
                if cell.e > CELL_E_SPLIT_THRESHOLD and len(empty_neighbors) > 0 and random.random() < CELL_SPLIT_CHANCE and not food_neighbors:

                    neighbor = random.choice(empty_neighbors)
                    next_neighbor = next_map[neighbor.y][neighbor.x]
                    
                    next_neighbor.absorb_energy(10)
                    next_neighbor.species = next_cell.species
                    next_neighbor.color = next_cell.color
                    next_cell.lose_energy(10)
                    
                    if next_cell.state == CellState.DEAD:
                        continue


                # SHARE ...sets local min to 25
                if cell.e > 25 and len(non_empty_neighbors) > 0:

                    neighbor = random.choice(non_empty_neighbors)
                    next_neighbor = next_map[neighbor.y][neighbor.x]

                    # If the neighbor is not it's species, don't share
                    if next_neighbor.species != next_cell.species:
                        continue
                    
                    # Now both modifications happen to cells within the same next_map
                    next_neighbor.absorb_energy(CELL_SHARE_E)
                    next_cell.lose_energy(CELL_SHARE_E)

                    if next_cell.state == CellState.DEAD:
                        continue

                    # Cells that share will cost less to sustain
                    next_cell.lose_energy(1)
                    continue



                # EAT
                if len(food_neighbors) > 0:
                    neighbor = random.choice(food_neighbors)
                    next_neighbor = next_map[neighbor.y][neighbor.x] 
                    
                    next_neighbor.lose_energy(CELL_EAT_E)
                    next_cell.absorb_energy(CELL_EAT_E)


                # Living cost
                next_cell.lose_energy(CELL_LIVE_COST)

        self.map = next_map


    def get_neighbors(self, x, y, cell_type=None):
        """Returns a list of neighbors from x,y"""
        neighbors = []
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                # Skip self
                if dx == 0 and dy == 0:
                    continue
                
                nx, ny = x + dx, y + dy
                
                # Check if within board
                if 0 <= nx < self.board_size and 0 <= ny < self.board_size:
                    this_cell = self.map[ny][nx]

                    # Check for type
                    if not cell_type:
                        neighbors.append(this_cell)
                    elif this_cell.state == cell_type:
                        neighbors.append(this_cell)

        return neighbors


    def spawn_food(self):
        for i in range(TOTAL_FOOD):
            food_cell = self.map[random.randint(0, self.board_size - 1)][random.randint(0, self.board_size - 1)]
            food_cell.state = CellState.FOOD
            food_cell.e = FOOD_E

    
    def create_cell_map(self):
        return [[Cell(x, y) for x in range(self.board_size)] for y in range(self.board_size)]
    
    def seed_life(self):
        center = self.board_size // 2

        # Spawn species 1
        self.map[center][0].absorb_energy(SEED_START_E)

        # Spawn species 2
        self.map[center][-1].absorb_energy(SEED_START_E)
        self.map[center][-1].species = 2
        self.map[center][-1].color = "blue"

    def draw(self, surface):
        for y, row in enumerate(self.map):
            for x, cell in enumerate(row):
                tile_x = self.tile_size * x
                tile_y = self.tile_size * y
                rect = pygame.Rect(tile_x, tile_y, self.tile_size, self.tile_size)
                cell.draw(surface, rect)

    def draw_scene(self, name):
        pass


    def get_total_e(self):
        total = 0
        for y, row in enumerate(self.map):
            for x, cell in enumerate(row):
                if cell.state == CellState.ALIVE:
                    total += cell.e

        return total
