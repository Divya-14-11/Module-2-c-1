from turtle import *
import colorsys

screen = Screen()
screen.setup(800, 800)
screen.bgcolor("black")
screen.title("Triangle Vortex")

t = Turtle()
t.speed(0)
t.width(2)
t.hideturtle()

h = 0       # for rainbow color
length = 300
rotation = 3

for i in range(150):
    # smooth rainbow color
    r, g, b = colorsys.hsv_to_rgb(h, 1, 1)
    t.pencolor(r, g, b)

    # draw one big triangle
    for j in range(3):
        t.forward(length)
        t.left(120)

    t.left(rotation)   # small rotation creates spiral
    h += 0.03          # next color

screen.mainloop()