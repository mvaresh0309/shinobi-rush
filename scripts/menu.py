import pygame
import asyncio



class MainMenu:
    def __init__(self,game):
        self.game = game
        self.options = ['Play','Exit']
        self.selected = 0
        self.title_font = pygame.font.Font(None,90)
        self.font = pygame.font.Font(None,52)
        self.small_font = pygame.font.Font(None,32)
        self.option_rects = []


    def draw_text(self,surf,text,font,color,center):
        shadow = font.render(text,True,(0,0,0))
        surf.blit(shadow,shadow.get_rect(center = (center[0]+3,center[1]+3)))
        img = font.render(text,True,color)
        rect = img.get_rect(center = center)
        surf.blit(img,rect)
        return rect

    async def run(self,message = ''):
        #Shows the menu, returns play or exit
        g = self.game
        self.selected = 0
        while True:
            #Reuse the game's own background and clouds so the menu matches the game
            g.display2.blit(g.assets['background'],(0,0))
            g.clouds.update()
            g.clouds.render(g.display2,offset = (0,0))
            screen = pygame.transform.scale(g.display2,g.window.get_size())
            w,h = screen.get_size()

            self.draw_text(screen,'SHINOBI RUSH',self.title_font,(255,255,255),(w//2,110))

            if g.best_level>0:
                best = 'Highest Level: %d/%d'%(g.best_level,g.total_levels)
            else:
                best = "Highest Level: -"

            self.draw_text(screen,best,self.small_font,(255,215,0),(w//2,175))

            if message:
                self.draw_text(screen,message,self.small_font,(140,255,140),(w//2,210))
            self.option_rects = []
            for i, option in enumerate(self.options):
                if i == self.selected:
                    color, text = (255,215,0), '>' + option + '<'
                else:
                    color,text = (255,255,255),option
                rect = self.draw_text(screen,text,self.font,color,(w//2,290+i*65))
                self.option_rects.append(rect.inflate(60,20))

            self.draw_text(screen,'W/S or Arrows + Enter, or use the mouse',self.small_font,(230,230,230),(w//2,h-30))

            g.window.blit(screen,(0,0))
            pygame.display.update()
            g.clock.tick(60)
            await asyncio.sleep(0)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return 'exit'
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_UP,pygame.K_w):
                        self.selected = (self.selected-1)%len(self.options)
                    elif event.key in (pygame.K_DOWN,pygame.K_s):
                        self.selected = (self.selected+1)%len(self.options)
                    elif event.key in (pygame.K_RETURN,pygame.K_KP_ENTER,pygame.K_SPACE):
                        return self.options[self.selected].lower()

                if event.type == pygame.MOUSEMOTION:
                    for i,rect in enumerate(self.option_rects):
                        if rect.collidepoint(event.pos):
                            self.selected = i

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for i,rect in enumerate(self.option_rects):
                        if rect.collidepoint(event.pos):
                            return self.options[i].lower()