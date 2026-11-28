import pygame

class PhysicsEntity:
    def __init__(self,game,ent_type,pos,size):
        self.game = game
        self.ent_type = ent_type
        self.pos = list(pos) #If passed as list, dont want to work with a reference to the list but rather the list itself. So I am doing this typecasting
        self.size = size
        self.velocity = [0,0]

    def update(self,movement=(0,0)):
        frame_movement = (movement[0]+self.velocity[0],movement[1]+self.velocity[1]) #A Vector representing how much the entity should be moved in this frame based on how much we want to force it to move in this particular frame on top of its velocity.


        self.pos[0]+=frame_movement[0] #X Pos
        self.pos[1]+=frame_movement[1] #Y Pos

    def render(self,surface):
        surface.blit(self.game.assets['player'],self.pos) #We will fill this out later. As of rn just placeholder some stuff is there!