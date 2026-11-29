import pygame

NEIGHBOUR_OFFSETS = [(-1,0),(-1,-1),(0,-1),(1,-1),(1,0),(0,0),(-1,1),(0,1),(1,1)] #All the permutations of -1 to 1 
#We just kind of want the tiles nearby the player entity and then check for collisions from there. We know the player's position and we can look up the
#nearby tiles rather than checking collision for all tiles with our player entity

PHYSICS_EN_TILES = {'grass','stone'}

class Tilemap:
    def __init__(self,game,tile_size = 16):
        self.game = game
        self.tile_size = tile_size
        self.tilemap = {} #Going to map each tile with its location. Hence a dictionary xD 
        self.offgrid_tiles = []

        for i in range(10):
            self.tilemap[str(3+i)+';10'] = {'type':'grass','variant':1,'position':(3+i,10)}
            self.tilemap['10;'+str(i+5)] = {'type':'stone','variant':1,'position':(10,i+5)}

    #Found this collision tactic in an example code!
    def tiles_around(self,position): #Handling Collisions Efficiently is the purpose of this function kind of
        tiles = []
        tile_location = (int(position[0]//self.tile_size),int(position[1]//self.tile_size)) #pass in the pixel position and convert into a grid position!
        for offset in NEIGHBOUR_OFFSETS:
            check_loc = str(tile_location[0]+offset[0]) + ';' + str(tile_location[1]+offset[1])
            if check_loc in self.tilemap:
                tiles.append(self.tilemap[check_loc])
        return tiles 


    def physics_rects_near(self,pos): #Filter the nearby tiles for things that have physics enabled and check for collision! Convert it all into pygame.rect
        rects = []
        for tile in self.tiles_around(pos):
            if tile['type'] in PHYSICS_EN_TILES:
                rects.append(pygame.Rect(tile['position'][0]*self.tile_size,tile['position'][1]*self.tile_size,self.tile_size,self.tile_size))
        return rects


    def render(self,surface,offset = (0,0)):
        for tile in self.offgrid_tiles:
            surface.blit(self.game.assets[tile['type']][tile['variant']],(tile['position'][0]-offset[0],tile['position'][1]-offset[1])) #-ve because if u move camera right, everthing moves left!


        for x in range(offset[0]//self.tile_size,(offset[0]+surface.get_width())//self.tile_size+1): #A Better way to render the tiles based on the camera movements. Just optimization(in general)!
            for y in range(offset[1]//self.tile_size,(offset[1]+surface.get_height())//self.tile_size+1):
                loc = str(x)+';'+str(y)
                if loc in self.tilemap:
                    tile = self.tilemap[loc]
                    surface.blit(self.game.assets[tile['type']][tile['variant']],
                                    (tile['position'][0]*self.tile_size-offset[0],
                                    tile['position'][1]*self.tile_size-offset[1])
                                )

