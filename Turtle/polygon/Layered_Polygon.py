from turtle import *
tracer(1,0)
speed(10)

teleport(0,400)
#setworldcoordinates()
size = 10
corners = 1 


while 1:
    corners += 1 
    angle = 360 / corners
    print(f"Angle={angle}")
    for i in range(corners):
        forward(size)
        right(angle)


input()
