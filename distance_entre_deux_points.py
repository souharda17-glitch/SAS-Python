#Distance entre deux points
x1 = int(input("x1:"))
y1 = int(input("y1:"))
x2 = int(input("x2:"))
y2 = int(input("y2:"))

print("x1:", x1)
print("y1:", y1)
print("x2:", x2)
print("y2:", y2)

import math
distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
print(f"Distance :  {distance:.2f} KM")