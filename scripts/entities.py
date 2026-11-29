import pygame

class PhysicsEntity:
    def __init__(self,game,ent_type,pos,size):
        self.game = game
        self.ent_type = ent_type
        self.pos = list(pos) #If passed as list, dont want to work with a reference to the list but rather the list itself. So I am doing this typecasting
        self.size = size
        self.velocity = [0,0]
        self.collisions = {'up':False,'down':False,'right':False,'left':False}

    def rect(self):
        return pygame.Rect(self.pos[0],self.pos[1],self.size[0],self.size[1])

    def update(self,tilemap,movement=(0,0)):
        self.collisions = {'up':False,'down':False,'right':False,'left':False}



        frame_movement = (movement[0]+self.velocity[0],movement[1]+self.velocity[1]) #A Vector representing how much the entity should be moved in this frame based on how much we want to force it to move in this particular frame on top of its velocity.

        self.pos[0]+=frame_movement[0] #X Pos
        entity_rect = self.rect()
        for rect in tilemap.physics_rects_near(self.pos):
            if entity_rect.colliderect(rect):
                if frame_movement[0]>0:
                    entity_rect.right = rect.left
                    self.collisions['right'] = True
                if frame_movement[0] <0:
                    entity_rect.left = rect.right
                    self.collisions['left'] = True

                self.pos[0] = entity_rect.x


        self.pos[1]+=frame_movement[1] #Y Pos
        entity_rect = self.rect()
        for rect in tilemap.physics_rects_near(self.pos):
            if entity_rect.colliderect(rect):
                if frame_movement[1]>0:
                    entity_rect.bottom = rect.top
                    self.collisions['down'] = True
                if frame_movement[1] <0:
                    entity_rect.top = rect.bottom
                    self.collisions['up'] = True

                self.pos[1] = entity_rect.y

        self.velocity[1] = min(5,self.velocity[1]+0.1) #Basically does self.velocity[1]+=0.1 but we are capping the velocity at 5..like terminal velocity basically. Like Gravity!

        if self.collisions['down'] or self.collisions['up']:
            self.velocity[1] = 0 #If it falls off the tiles, make it go slowly accelrate!
       

    def render(self,surface,offset = (0,0)):
        surface.blit(self.game.assets['player'],(self.pos[0]-offset[0],self.pos[1]-offset[1])) #We will fill this out later. As of rn just placeholder some stuff is there!