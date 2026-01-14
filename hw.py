from turtle import *
screen=Screen()
screen.setup(700,700)
screen.title("hexagon rainbow")
t=Turtle()
screen.bgcolor("black")
colors=["cyan","yellow","orange","red","blue","green"]
while True:
    for i in range(3):
     t.pencolor(colors[i])    
     t.forward(301+i)
     t.left(121)
    t.right(5)
 
   
screen.mainloop