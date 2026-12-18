#escape the classroom 
#red ecpases wants toclassroom
#Blue bg, horizontal movement,bounce off right wall
import random
import pygame

pygame.init()


SCREEN_WIDTH = 500
SCREEN_HEIGHT = 500
display_surface = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)
background_image = pygame.transform.scale(
    pygame.image.load("bg.png").convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

BLUE = (0, 0, 255)
RED = (255, 0, 0)

class Sprite(pygame.sprite.Sprite):

    def __init__(self, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(RED)
        self.height = height
        self.width = width
    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False


sp1 = Sprite(20, 30)

exit = False
clock = pygame.time.Clock()

while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == SPRITE_COLOR_CHANGE_EVENT:
            sp1.change_color()




    pygame.display.flip()
    clock.tick(240)

pygame.quit()