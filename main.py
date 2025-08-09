import pygame
import sys
from board import Board
from globals import * 
class Game:
    def __init__(self):
        # Phygame setup
        pygame.init()
        self.screen_w = 720
        self.screen_h = 720
        self.screen = pygame.display.set_mode((self.screen_w, self.screen_h))
        pygame.display.set_caption("Physarum")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Consolas", 20)

        self._new_game()


    def _new_game(self):
        # Game state
        self.running = True
        self.paused = False
        self.generation = 0

        # Game components
        self.board = Board(self.screen_w, self.screen_h, BOARD_SIZE)


    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
        pygame.quit()
        sys.exit()


    def restart(self):
        self._new_game()


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.paused = True
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                if event.key == pygame.K_r:
                    self.restart()


    def update(self):
        if not self.paused:
            self.board.update()
            self.generation += 1
        
    
    def draw(self):
        self.screen.fill("black")
        self.board.draw(self.screen)

        pause_status = 'Paused' if self.paused else 'Running'
        debug_text = self.font.render(pause_status, True, (0, 0, 0))
        gen_text = self.font.render(f'Generation: {self.generation}', True, (0, 0, 0))
        total_e_text = self.font.render(f'Total e: {self.board.get_total_e()}', True, (0, 0, 0))
        
        self.screen.blit(debug_text, (10, 10))
        self.screen.blit(gen_text, (10, 30))
        self.screen.blit(total_e_text, (10, 50))

        # Update the full display Surface to the screen
        pygame.display.flip()
        
        # Limit frame rate
        self.clock.tick(FPS)
    

if __name__ == "__main__":
    game = Game()
    game.run()