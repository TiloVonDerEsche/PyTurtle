from turtle import *
size = float(input("Size: "))
corners = int(input("Corners: "))
angle = 360 / corners
print(f"Angle={angle}")
s=1
for i in range(corners):
    speed(s)
    forward(size)
    right(angle)
    s+=s
    print(s)

input()
