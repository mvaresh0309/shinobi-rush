import pygame
import sys
from scripts.entities import PhysicsEntity,Player
from scripts.utility import load_image,load_images,Animation
from scripts.tiles import Tilemap
from scripts.clouds import Clouds


# Both WASD and Arrows Work in this Game. My suggestion is, once you start playing, PLEASE stick to any one and then move ahead! If you jumble between the layouts in between, it might not work.
# For example, S and UP-ARROW will not do ANYTHING

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('Shinobi Rush')
        self.window = pygame.display.set_mode((640,480))
        self.display = pygame.Surface((320,240))
        self.clock = pygame.time.Clock()

        self.movement = [False,False] #One particular direction +ve axis or -ve axis ! This is NOT X,Y!!! It is either X+,X- or Y+,Y-

        self.assets = {
            'player': load_image('entities/player.png'),
            'decor': load_images('tiles/decor'),
            'grass': load_images('tiles/grass'),
            'large_decor': load_images('tiles/large_decor'),
            'stone':load_images('tiles/stone'),
            'background':load_image('background.png'),
            'clouds': load_images('clouds'),
            'player/idle':Animation(load_images('entities/player/idle'),img_dur=6),
            'player/run':Animation(load_images('entities/player/run'),img_dur=4),
            'player/jump':Animation(load_images('entities/player/jump')),
            'player/slide':Animation(load_images('entities/player/slide')),
            'player/wall_slide':Animation(load_images('entities/player/wall_slide')),



        }
        self.clouds = Clouds(self.assets['clouds'],count=16)
        self.player = Player(self,(50,50),(8,15))

        self.tilemap = Tilemap(self,tile_size=16)
        self.tilemap.load('map.json')

        self.camera = [0,0]

    def run(self):
        while True:
            self.display.blit(self.assets['background'],(0,0))


            self.player.update(self.tilemap,(self.movement[1]-self.movement[0],0))

            player_center = self.player.rect().center
            self.camera[0] = player_center[0] - self.display.get_width()//2
            self.camera[1] = player_center[1] - self.display.get_height()//2
            render_scroll = (self.camera[0],self.camera[1])


            self.clouds.update()
            self.clouds.render(self.display,offset = render_scroll)



            self.tilemap.render(self.display,offset = render_scroll)

            self.player.render(self.display,offset = render_scroll)


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT or event.key == pygame.K_a: #Here, One event means press or release. HOLDING THE KEY doesnt count across multiple frames.
                        self.movement[0] = True
                    if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.movement[1] = True
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.player.velocity[1] = -3

                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.movement[0] = False
                    if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.movement[1] = False
            self.window.blit(pygame.transform.scale(self.display,self.window.get_size()),(0,0))
            pygame.display.update()
            self.clock.tick(60) #60FPS Game



Game().run()
