import pygame as pg
import json
import numpy as np
import time

frames = pg.time.Clock()


with open("x_coefs.json", "r") as file:
    x_coefs = json.load(file)

with open("y_coefs.json", "r") as file:
    y_coefs = json.load(file)

with open("drawingdata.json", "r") as file:
    data = json.load(file)

x_real = []
y_real = []
for dat in data:
    x_real.append(dat["x"])
    y_real.append(dat["y"])

x_real = np.array(x_real)
y_real = np.array(y_real)

L = x_coefs[0]["L"]
del x_coefs[0]

CENTER = [x_coefs[0]["x"], y_coefs[0]["y"]]
del x_coefs[0]
del y_coefs[0]

N = len(x_coefs)-1

t = np.arange(0, 2*L, 1) #L timesteps (length of whole motion), it then starts at 0 again


def FourierSum(t, n, coefs):
    fsum = np.zeros(len(t))
    #print(fsum, coefs[0])
    fsum += np.float64(coefs[0]["a0"])
    for i in range (1, n+1):
        fsum += coefs[i]["an"]*np.cos(i*np.pi*t/L)
        fsum += coefs[i]["bn"]*np.sin(i*np.pi*t/L)
    return fsum

fourier_x = FourierSum(t, N, x_coefs)
fourier_y = FourierSum(t, N, y_coefs)


pg.init()
screen = pg.display.set_mode((800, 800))
pg.display.set_caption("Title")
running = True

def keypress(key):
    pass

def render(fx, fy, CENTER, real=False):
    if real:
        color = (0, 0, 0)            
    else:
        color = (0, 125, 125)
    for i in range (1, len(fx)):
        for j in range (1, i):
            if real:
                pg.draw.line(screen, color, (fx[j-1], fy[j-1]), (fx[j], fy[j]), 3)
            else:
                pg.draw.line(screen, color, (CENTER[0] + fx[j-1], CENTER[1] + fy[j-1]), (CENTER[0] + fx[j], CENTER[1] + fy[j]), 3)

        if real:
            time.sleep(0.005)
        else:
            time.sleep(0.007)
        pg.display.flip()

keys_down = {}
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

    render(x_real, y_real, [0, 0], real=True)
    render(fourier_x, fourier_y, CENTER)
            
    pg.display.flip()
pg.quit()