from turtle import *
size = float(input("Size: "))
corners = int(input("Corners: "))
angle = 360 / corners
print(f"Angle={angle}")
for i in range(corners):
    forward(size)
    right(angle)


input()
