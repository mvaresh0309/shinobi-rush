# Shinobi Rush

HELLO EVERYONE!! Welcome to Shinobi Rush.

*Dash through the levels. Outsmaet the enemies. Keep having fun  and Keep Moving.!!*

**Shinobi Rush** is a 2D Pixel-Art type action platformer game built primarily with Python and Pygame. 

*Make your way through four levels, avoid enemy projects, use effective use of your limited jumps and a timed dash attack to take out the enemies effectively.*


## Play Shinobi Rush

**[Play in your browser on itch.io](https://mvaresh0309.itch.io/shinobi-rush)**

No download or installation is needed. **YES!!! YOU READ IT RIGHT!!**. Open the game, select **Run Game**, wait for a few seconds(please be patient xd...it might be a bit slow on the first try) and **play** and have fun !!

**A DESKTOP OR LAPTOP WITH A KEYBOARD IS ONLY COMPATIBLE; TOUCHSCREEN CONTROLS ARENT CURRENT SUPPORTED**

## Gameplay
Your goal in the game is to clear all the **four** levels. You **MUST** defeat every single enemy in the current level to advance. 

And Hey! If I were you, I would **watch out for the incoming projectiles**!!. Getting hit by one of those ugly cheeky bois or **falling into the void** will **KILL** you and it would restart the **currrent level**.

BTW, The MAIN MENU also displays the highest level **that you have reached THUS FAR** which is being stored locally on the web browser on the API keys! So, even if u open and close it again, IT WILL BE SAVED..**HURRAY!!**


### Movement and combat

- **Move:** Travel left and right across the level.
- **Jump:** The player can jump up to four times before touching the ground again.
- **Wall slide / wall jump:** Use walls to control a fall and jump away from a wall.
- **Dash:** Perform a fast dash. During the active part of the dash, the player is protected from enemy projectiles; colliding with an enemy while dashing defeats it.
- **Survive:** If an enemy projectile hits the player, the current level restarts.
- **Progress:** Clear the enemies in a level to advance. The game records the highest level reached.



### Controls
| Action | Key |
| --- | --- |
| Move left | `A` or `←` |
| Move right | `D` or `→` |
| Jump | `W` or `↑` |
| Dash | `X` |
| Return to main menu | `Esc` |

**Main menu**

| Action | Control |
| --- | --- |
| Move through options | `W` / `S` or `↑` / `↓` |
| Select an option | `Enter`, `Numpad Enter`, or `Space` |
| Select with the mouse | Hover over an option and left-click |


### Fundae Tips
- **Use your dash carefully.** - Dashing into an enemy is the ONLY way to kill one and while dashing, you are **INVINCIBLE** and those nasty projectiles can't do anything to you.

- **Do not forget that you get ONLY 4 Jumps before hitting a ground** - You can jump UPTO 4 times ONLY before landing.

- **Use the Walls!** - The Wall Sliding Technique slows your fall and lets you jump(rebound) from a wall the moment you press **W**
- **Keep Moving.** - Watch Enemy positions and time your jumps perfectly and dash around incoming projectiles


## Features
- Four levels built from custom level editor which can be used to make any sort of map with the available resources.
- Responsive movement with multi-jumping, wall sliding, wall jumping and dashing similar to how a Ninja Moves(**Ninja Hattori FOR THE WIN!!!**)
- Enemies that patrol their respective platforms and are devoted to killing you by firing projectiles.
- Dash based enemy takedowns and temporary projectile protection during the active dash.
- Best Level Progress Saving
- A Browser version packaged with Pygbag available for play on itch.io(that is the link i gave before!)
- Camera Tracking, clouds, particle effects, sparks and screenshake(**One cool thing which i loved implementing was making leaves fall off the trees when a player dashes through a tree!!!**)


## Screenshots

### Main Menu
![Shinobi Rush Main Menu](screenshots/main-menu.png)

### Gameplay
![Basic Level 1](screenshots/basic1.png)

### Enemy Encounter
![Enemy Takedown](screenshots/Kill3.jpeg)

### Jumping
![Jump](screenshots/Jump1.jpeg)

### Gameplay Effects
![Gameplay Effects](screenshots/rands.jpeg)




## Tech Stack

- **Python** - I used python as the main programming language for the entire game!
- **Pygame** - This is a library under python which I imported and used for the game window, rendering, input, audio and the entire game framework was revolving around this.
- **Pygbag** - I used this for the Browser/WebAssembly compatability
- **FFmpeg** - This was used for creating OGG copies(which is what is recommended in itch.io) of the game's WAV Audios for browser playback


### Versions used for the current browser build:
- Python `3.14.7`
- pygame-ce `2.5.8`
- Pygbag `0.9.3`

These are the versions used during development and testing of the current browser build; other versions have not necessarily been tested.


## Project structure

```text
shinobi-rush/
├── main.py                 # Async entry point used by Pygbag
├── game.py                 # Game setup, level flow, rendering, and input
├── editor.py               # Optional tilemap editor for development
├── pygbag.ini              # Excludes the local virtual environment from web builds
├── scripts/
│   ├── entities.py          # Player/enemy physics, movement, and behaviour
│   ├── tiles.py             # Tilemap loading, rendering, and collision helpers
│   ├── menu.py              # Main menu
│   ├── save.py              # Desktop and browser progress saving
│   ├── utility.py           # Image loading and animation helpers
│   ├── clouds.py            # Scrolling cloud background
│   ├── particle.py          # Particle effects
│   └── spark.py             # Spark effects
└── data/
    ├── images/              # Player, enemy, tile, and effect sprites
    ├── maps/                # Four JSON level maps (0.json–3.json)
    ├── sfx/                 # WAV and OGG sound-effect files
    └── music.wav / music.ogg
```



## How it was made

I wrote the entire game in python using the Pygame Community Edition(`pygame-ce`).
The entire repo has been split into several seperate modules for the game flow, the entities, the tilemap that is being rendered on the window, menus, animations, particles involved, the vlouds, sparks and most importantly **savings**. 

The layout for each level can be customized by running the editor.py file which is how i was able to customize the maps.

One thing which I would like to add on is that, the progress i saved seperately from the game assets: desktop builds use the OS's application-data folder, while the browser build uses `localStorage` for the itch.io page's origin.


## Browser build

In case you want to customize the maps or smth with the help of the level editor,once you are done do the following!  **OFCOURSE MAKE SURE U HAVE PYGBAG,PYGAME AND STUFF INSTALLED!! USE LLMS FOR GUIDANCE LOL**

The playable browser build is distributed through itch.io. The packaged HTML5 archive is generated with Pygbag:

```powershell
python -m pygbag --archive .
```

This produces `build/web.zip`. 

Upload that ZIP to an itch.io project set to **HTML**, and enable **This file will be played in the browser**. The archive must contain `index.html` at its root. The local `.venv` directory is excluded from the archive through `pygbag.ini` and should not be uploaded.

And you can have your OWN CUSTOM GAME!!! WAAAALAAAAAHH!!!



## Why I made it?

I am right now in my winter break of college and felt too bored. So, I just thought of creating a game for fun. But, starting off with some high level stuff like unity,unreal engine felt a little over-the-top for a beginner who knows nothing about game mechanics nor the tricks revolving around game dev.

So, I thought of exploiting the thing I was good at, Python!!!

**That is when i discovered PyGame** Then i started watching alot of tutorials, reading alot about it, implemented some stuff onto this game along the way by watching some tutorials and ye thats pretty much it.

I had some real good fun making the leaves fall when dashing, the collision mechanics, and the **most fun was the saving progress part which i spent alot of time researching ways about and then wrote stuff on a notebook and then typed it out and thank god it finally worked**


**I used open-source resources provided by the youtuber DaFluffy for the data part of the game**


## AI Usage
I used the help of ChatGPT for making my python game run properly on the itch.io portal with the help of pygbag.ini as that part was something which was out of my domain of knowledge.
Other than that, I used ChatGPT for debugging when my saving part of the code didn't work.








---
Thank you so much to who-ever read this and went through my repo. It would mean the world if you play the game using the link and give me some comments to make Shinobi Rush even better!!!!
And once again

Thanks for Playing **Shinobi Rush**!⚔️
