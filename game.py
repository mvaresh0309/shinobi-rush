import pygame
from scripts.entities import PhysicsEntity,Player,Enemy
from scripts.utility import load_image,load_images,Animation
from scripts.tiles import Tilemap
from scripts.clouds import Clouds
import random
from scripts.particle import Particle
import math
from scripts.spark import Spark
from scripts.menu import MainMenu
from scripts.save import load_best_level,save_best_level
import asyncio
import sys
IS_WEB = sys.platform == "emscripten"
AUDIO_EXT = "ogg" if IS_WEB else "wav"




# Both WASD and Arrows Work in this Game. My suggestion is, once you start playing, PLEASE stick to any one and then move ahead! If you jumble between the layouts in between, it might not work.
# For example, S and UP-ARROW will not do ANYTHING

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('Shinobi Rush')
        self.window = pygame.display.set_mode((640,480))
        self.display = pygame.Surface((320,240),pygame.SRCALPHA)

        self.display2 = pygame.Surface((320,240))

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
            'particle/leaf': Animation(load_images('particles/leaf'),img_dur=20,loop=False),
            'particle/particle': Animation(load_images('particles/particle'),img_dur=6,loop=False),
            'enemy/idle': Animation(load_images('entities/enemy/idle'),img_dur=6),
            'enemy/run': Animation(load_images('entities/enemy/run'),img_dur=4),
            'gun': load_image('gun.png'),
            'projectile':load_image('projectile.png'),

        }

        self.sfx = {
            'jump': pygame.mixer.Sound(f'data/sfx/jump.{AUDIO_EXT}'),
            'dash': pygame.mixer.Sound(f'data/sfx/dash.{AUDIO_EXT}'),
            'hit': pygame.mixer.Sound(f'data/sfx/hit.{AUDIO_EXT}'),
            'shoot': pygame.mixer.Sound(f'data/sfx/shoot.{AUDIO_EXT}'),
            'ambience': pygame.mixer.Sound(f'data/sfx/ambience.{AUDIO_EXT}'),
        }
        self.sfx['ambience'].set_volume(0.2)
        self.sfx['shoot'].set_volume(0.2)
        self.sfx['dash'].set_volume(0.2)
        self.sfx['hit'].set_volume(0.5)
        self.sfx['jump'].set_volume(0.2)


        self.clouds = Clouds(self.assets['clouds'],count=16)
        self.player = Player(self,(50,50),(8,15))

        self.tilemap = Tilemap(self,tile_size=16)


        self.total_levels = 4
        self.best_level = min(load_best_level(),self.total_levels)
        self.menu = MainMenu(self)
        self.menu_message = ''

        self.level = 0
        self.load_level(self.level)

        self.screenshake = 0


    def record_progress(self):
        reached = self.level + 1
        if reached> self.best_level:
            self.best_level = reached
            save_best_level(self.best_level)

    def start_new_game(self):
        self.level = 0
        self.movement = [False,False]
        self.player.velocity = [0,0]
        self.player.dashing = 0
        self.load_level(self.level)
        self.record_progress()

    def load_level(self,map_id):
        self.tilemap.load('data/maps/'+str(map_id)+'.json')
        self.leaf_spawners = []
        for tree in self.tilemap.extract([('large_decor',2)],keep=True):
            self.leaf_spawners.append(pygame.Rect(4+tree['position'][0],4+tree['position'][1],23,13))


        self.enemies = []

        for spawner in self.tilemap.extract([('spawners',0),('spawners',1)]):
            if spawner['variant']== 0:
                self.player.pos = spawner['position']
                self.player.air_time = 0
            else:
                self.enemies.append(Enemy(self,spawner['position'],(8,15)))
                

        self.particles = []
        self.tree_triggered_this_dash = False

        self.projectiles = []

        self.sparks = []


        self.camera = [0,0]

        self.dead = 0

        self.transition = -30

        self.void_y = max(t['position'][1] for t in self.tilemap.tilemap.values()) * 16 + 600

    async def show_exit_screen(self):
        pygame.mixer.music.stop()
        self.sfx['ambience'].stop()

        self.window.fill((20, 20, 30))

        title_font = pygame.font.Font(None, 58)
        message_font = pygame.font.Font(None, 30)

        title = title_font.render(
            'THANKS FOR PLAYING!',
            True,
            (255, 215, 0)
        )

        message = message_font.render(
            'You can safely close this tab.',
            True,
            (255, 255, 255)
        )

        self.window.blit(
            title,
            title.get_rect(center=(320, 205))
        )

        self.window.blit(
            message,
            message.get_rect(center=(320, 270))
        )

        pygame.display.flip()

        # Give the browser time to display the final frame.
        await asyncio.sleep(0)
        await asyncio.sleep(0)

    async def run(self):
        pygame.mixer.music.load(f'data/music.{AUDIO_EXT}')
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)

        while True:
            choice = await self.menu.run(self.menu_message)
            self.menu_message = ''
            if choice == 'exit':
                await self.show_exit_screen()
                return
            self.start_new_game()
            result = await self.play()
            if result == 'exit':
                await self.show_exit_screen()
                return


    async def play(self): 
        self.sfx['ambience'].play(-1)
        while True:
            self.display.fill((0,0,0,0))
            self.display2.blit(self.assets['background'],(0,0))

            self.screenshake = max(0,self.screenshake-1)

            if not len(self.enemies): #Killed all enemies
                self.transition+=1
            
            if self.transition<0:
                self.transition+=1
                
            if self.transition>30:
                if self.level >= self.total_levels -1 :
                    self.menu_message = 'You cleared every level! GOOD JOB MAN!! HAVE FUN NOW!'
                    self.sfx['ambience'].stop()
                    return
                self.level +=1
                self.load_level(self.level)
                self.record_progress()

            if self.dead:
                self.dead += 1
                if self.dead >= 10:
                    self.transition = min(30,self.transition+1)

                if self.dead >40:
                    self.load_level(self.level) #RESTART BABY!


            player_center = self.player.rect().center
            self.camera[0] = player_center[0] - self.display.get_width()//2
            self.camera[1] = player_center[1] - self.display.get_height()//2
            render_scroll = (self.camera[0],self.camera[1])




            is_dashing = abs(self.player.dashing)>50

            if not is_dashing:
                self.tree_triggered_this_dash = False
            else:
                nearby_trees = []
                for rect in self.leaf_spawners:
                    distance = math.hypot(player_center[0]-rect.centerx,player_center[1]-rect.centery)
                    if distance<26:
                        nearby_trees.append((distance,rect))
                #Trigger the effect only ONCE per dash
                if nearby_trees and not self.tree_triggered_this_dash:
                    #select the closest tree
                    _, rect = min(nearby_trees, key= lambda tree: tree[0])
                    self.tree_triggered_this_dash = True

                    #Spawn a small burst of leaves
                    for _ in range(random.randint(2,4)):
                        pos = (rect.x+random.random()*rect.width,rect.y + random.random()*rect.height)
                        leaf = Particle(self,'leaf',pos,velocity=[-0.1,0.3],frame = random.randint(0,20))
                        leaf.leaf_dirn = random.choice((-1,0,1))
                        self.particles.append(leaf)
                    
            
            self.clouds.update()
            self.clouds.render(self.display2,offset = render_scroll)



            self.tilemap.render(self.display,offset = render_scroll)

            for enemy in self.enemies.copy():
                kill = enemy.update(self.tilemap,(0,0))
                enemy.render(self.display,offset = render_scroll)
                if kill:
                    self.enemies.remove(enemy)

            if not self.dead:
                self.player.update(self.tilemap,(self.movement[1]-self.movement[0],0))
                self.player.render(self.display,offset = render_scroll)

            #[[x,y],dirn,timer]
            for projectile in self.projectiles.copy():
                projectile[0][0] += projectile[1]
                projectile[2] += 1
                img = self.assets['projectile']
                self.display.blit(img,(projectile[0][0]-img.get_width()/2-render_scroll[0],projectile[0][1] - img.get_height()/2 - render_scroll[1]))
                if self.tilemap.tile_check(projectile[0]): #Projectile hits a tile
                    self.projectiles.remove(projectile)
                    for i in range(4):
                        self.sparks.append(Spark(projectile[0],random.random()-0.5+(math.pi if projectile[1]>0 else 0),2+random.random())) #2 is the speed and we are adding some variance

                elif projectile[2] > 360: #Projectile timer capping!
                    self.projectiles.remove(projectile)
                elif abs(self.player.dashing)<50: #When you dash, you ARE INVINCIBLE!
                    if self.player.rect().collidepoint(projectile[0]):
                        self.projectiles.remove(projectile)
                        self.dead+=1
                        self.sfx['shoot'].play()
                        self.screenshake = max(16,self.screenshake)
                        for i in range(30):
                            angle = random.random()*math.pi*2
                            speed = random.random()*5
                            self.sparks.append(Spark(self.player.rect().center,angle,2+random.random()))
                            self.particles.append(Particle(self,'particle',self.player.rect().center,velocity=[math.cos(angle+math.pi)*speed*0.5,math.sin(angle+math.pi)*speed*0.5],frame = random.randint(0,7)))


            #Some Spark animation for polishing the game.
            for spark in self.sparks.copy():
                kill = spark.update()
                spark.render(self.display,offset = render_scroll)
                if kill:
                    self.sparks.remove(spark)



            display_mask = pygame.mask.from_surface(self.display)
            display_sill = display_mask.to_surface(setcolor=(0,0,0,180),unsetcolor=(0,0,0,0))

            for offset in [(-1,0),(1,0),(0,-1),(0,1)]:
                self.display2.blit(display_sill,offset)


            for particle in self.particles.copy():
                kill = particle.update()
                particle.render(self.display,offset = render_scroll)
                if particle.type == 'leaf':
                    particle.pos[0] += math.sin(particle.animation.frame*0.035)*0.3*particle.leaf_dirn
                if kill:
                    self.particles.remove(particle)


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.sfx['ambience'].stop()
                    return 'exit'
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.sfx['ambience'].stop()
                        return
                    if event.key == pygame.K_LEFT or event.key == pygame.K_a: #Here, One event means press or release. HOLDING THE KEY doesnt count across multiple frames.
                        self.movement[0] = True
                    if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.movement[1] = True
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        if self.player.jump():
                            self.sfx['jump'].play()
                    if event.key == pygame.K_x:
                        self.player.dash()                        

                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.movement[0] = False
                    if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.movement[1] = False


            if self.transition:
                transition_surf = pygame.Surface(self.display.get_size())
                pygame.draw.circle(transition_surf,(255,255,255),(self.display.get_width()//2,self.display.get_height()//2),(30-abs(self.transition))*8)
                transition_surf.set_colorkey((255,255,255))
                self.display.blit(transition_surf,(0,0))

            self.display2.blit(self.display,(0,0))
            screenshake_off = (random.random()*self.screenshake - self.screenshake/2,random.random()*self.screenshake-self.screenshake/2)
            self.window.blit(pygame.transform.scale(self.display2,self.window.get_size()),screenshake_off)
            pygame.display.update()
            self.clock.tick(60) #60FPS Game
            await asyncio.sleep(0)

