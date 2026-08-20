import pygame as pg
import json

frames = pg.time.Clock()


pg.init()
screen = pg.display.set_mode((800, 800))
pg.display.set_caption("Title")
running = True

def keypress(key):
    pass

keys_down = {}

coordslist = []

while running:
    frames.tick(60) #60fps
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    screen.fill((255, 255, 255))
    
    pressedKeys = pg.key.get_pressed() #liste med inputs

    mouse_pos = pg.mouse.get_pos()
    left_click = pg.mouse.get_pressed()[0]

    for event in pg.event.get(): #sjekker om brukeren har lukket vinduet
        if event.type == pg.QUIT:
            run = False
        if event.type == pg.KEYDOWN:
            if event.unicode:  # Bare hvis det er et synlig tegn
                keys_down[event.key] = event.unicode.upper()
            #if current_screen == "play" or current_screen == "preview" or current_screen == "editor":
            keypress(pg.key.name(event.key).upper())

        elif event.type == pg.KEYUP:
            if event.key in keys_down:
                del keys_down[event.key]

        if event.type == pg.MOUSEBUTTONDOWN: #adder scrolling med musehjulet både i editoren og i lvlslct
            if event.button == 1:
                keypress('click')
            
    if left_click:
        coordslist.append({"x": mouse_pos[0], "y": mouse_pos[1]})

    print(coordslist)
    if len(coordslist) > 1:
        for i in range (len(coordslist)-1):
            pg.draw.line(screen, (0, 0, 0), (coordslist[i]["x"], coordslist[i]["y"]), (coordslist[i+1]["x"], coordslist[i+1]["y"]), 3)

    pg.display.flip()

with open("drawingdata.json", "w") as file:
    json.dump(coordslist, file, indent=4)

pg.quit()