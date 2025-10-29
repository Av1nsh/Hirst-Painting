import turtle
from turtle import Turtle, Screen
from random import choice

# import colorgram
#
# colors = colorgram.extract('hirst-spot-painting.jpg', 10)
# rgb_colors = []
# for i in colors:
#     r = i.rgb.r
#     g = i.rgb.g
#     b = i.rgb.b
#     rgb_colors.append((r,g,b))
# print(rgb_colors)

color_list = [(189, 165, 136), (154, 165, 182), (185, 154, 162), (232, 223, 210), (111, 96, 80), (225, 214, 219)]
t = Turtle()
turtle.colormode(255)
t.speed("fastest")
t.hideturtle()

for i in range(-250,250,50):
    for j in range(-250,250,50):
        t.teleport(j,i)
        t.dot(20,choice(color_list))










screen = Screen()
screen.exitonclick()
