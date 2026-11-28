class Tilemap:
    def __init__(self,game,tile_size = 16):
        self.game = game
        self.tile_size = tile_size
        self.tilemap = {} #Going to map each tile with its location. Hence a dictionary xD 
        self.offgrid_tiles = [] #Will take care later!

        for i in range(10):
            self.tilemap[str(3+i)+';10'] = {'type':'grass','variant':1,'position':(3+i,10)}
            self.tilemap['10;'+str(i+5)] = {'type':'stone','variant':1,'position':(10,i+5)}

    def render(self,surface):
        for tile in self.offgrid_tiles:
            surface.blit(self.game.assets[tile['type']][tile['variant']],tile['position'])
        for location in self.tilemap:
            tile = self.tilemap[location]
            surface.blit(self.game.assets[tile['type']][tile['variant']],
                (tile['position'][0]*self.tile_size,
                tile['position'][1]*self.tile_size)
            )

