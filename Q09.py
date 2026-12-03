import math
angle = float(input("Enter angle in degrees: "))
r = math.radians(angle)
print("Sine:", round(math.sin(r), 4))
print("Cosine:", round(math.cos(r), 4))
if angle % 180 == 90:
    print("Tangent: undefined")
else:
    print("Tangent:", round(math.tan(r), 4))
