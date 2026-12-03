import pygame
import json


AUTOTILE_MAP = {
    tuple(sorted([(1,0),(0,1)])):0,
    tuple(sorted([(1,0),(0,1),(-1,0)])):1,
    tuple(sorted([(-1,0),(0,1)])):2,
    tuple(sorted([(-1,0),(0,-1),(0,1)])):3,
    tuple(sorted([(-1,0),(0,-1)])):4,
    tuple(sorted([(-1,0),(0,-1),(1,0)])):5,
    tuple(sorted([(1,0),(0,-1)])):6,
    tuple(sorted([(1, 0), (0, -1), (0, 1)])): 7,
    tuple(sorted([(1,0),(-1,0),(0,1),(0,-1)])):8



}

NEIGHBOUR_OFFSETS = [(-1,0),(-1,-1),(0,-1),(1,-1),(1,0),(0,0),(-1,1),(0,1),(1,1)] #All the permutations of -1 to 1 
#We just kind of want the tiles nearby the player entity and then check for collisions from there. We know the player's position and we can look up the
#nearby tiles rather than checking collision for all tiles with our player entity

PHYSICS_EN_TILES = {'grass','stone'}

AUTOTILE_TYPES = {'grass','stone'}

class Tilemap:
    def __init__(self,game,tile_size = 16):
        self.game = game
        self.tile_size = tile_size
        self.tilemap = {} #Going to map each tile with its location. Hence a dictionary xD 
        self.offgrid_tiles = []


    def extract(self,id_pairs,keep =False ):
        matches = []
        for tile in self.offgrid_tiles.copy():
            if (tile['type'],tile['variant']) in id_pairs:
                matches.append(tile.copy())
                if not keep:
                    self.offgrid_tiles.remove(tile)
        for loc in list(self.tilemap): #changed to list() because I got some error saying dictionary size changed during iteration coz of that del att he end of this loop.
            tile = self.tilemap[loc]
            if(tile['type'],tile['variant']) in id_pairs:
                matches.append(tile.copy())
                matches[-1]['position'] = matches[-1]['position'].copy()
                matches[-1]['position'][0] *= self.tile_size
                matches[-1]['position'][1] *= self.tile_size
                if not keep:
                    del self.tilemap[loc]
        return matches


    #Found this collision tactic in an example code!
    def tiles_around(self,position): #Handling Collisions Efficiently is the purpose of this function kind of
        tiles = []
        tile_location = (int(position[0]//self.tile_size),int(position[1]//self.tile_size)) #pass in the pixel position and convert into a grid position!
        for offset in NEIGHBOUR_OFFSETS:
            check_loc = str(tile_location[0]+offset[0]) + ';' + str(tile_location[1]+offset[1])
            if check_loc in self.tilemap:
                tiles.append(self.tilemap[check_loc])
        return tiles 



    def save(self,path):
        f = open(path,'w')
        json.dump({'tilemap':self.tilemap,'tile_size':self.tile_size,'offgrid':self.offgrid_tiles},f)
        f.close()

    def load(self,path):
        f = open(path,'r')
        map_data = json.load(f)
        self.tilemap = map_data['tilemap']
        self.tile_size= map_data['tile_size']
        self.offgrid_tiles = map_data['offgrid']

    #Added a function to check if there is a tile at the given position
    def tile_check(self,pos):
        tile_loc = str(int(pos[0]//self.tile_size)) + ';' + str(int(pos[1]//self.tile_size))
        if tile_loc in self.tilemap:
            if self.tilemap[tile_loc]['type'] in PHYSICS_EN_TILES:
                return self.tilemap[tile_loc]


    def physics_rects_near(self,pos): #Filter the nearby tiles for things that have physics enabled and check for collision! Convert it all into pygame.rect
        rects = []
        for tile in self.tiles_around(pos):
            if tile['type'] in PHYSICS_EN_TILES:
                rects.append(pygame.Rect(tile['position'][0]*self.tile_size,tile['position'][1]*self.tile_size,self.tile_size,self.tile_size))
        return rects

    def autotile(self):
        for loc in self.tilemap:
            tile = self.tilemap[loc]
            neighbours = set()
            for shift in [(1,0),(-1,0),(0,-1),(0,1)]:
                check_loc = str(tile['position'][0]+shift[0]) + ';' + str(tile['position'][1]+shift[1])
                if check_loc in self.tilemap:
                    if self.tilemap[check_loc]['type'] == tile['type']:
                        neighbours.add(shift)
            neighbours = tuple(sorted(neighbours))
            if (tile['type'] in AUTOTILE_TYPES) and (neighbours in AUTOTILE_MAP):
                tile['variant'] = AUTOTILE_MAP[neighbours]
                    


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

