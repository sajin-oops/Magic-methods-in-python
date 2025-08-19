# Magic methods
class Point:
    def __init__(self,x:int,y:int):
        self.x = x
        self.y = y
    def __str__(self):
        return f"Point {self.x}, {self.y}"

p = Point(2,4)
print(p)
'''
O/P
Point 2, 4
'''

