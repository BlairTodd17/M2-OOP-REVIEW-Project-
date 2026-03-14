import math
from basic_shape import BasicShape

class Circle(BasicShape):

    def __init__(self, x, y, r, n):
        super().__init__()
        self.x_center = x
        self.y_center = y
        self.radius = r
        self.name = n
        self.calc_area()

    def calc_area(self):
        self.area = math.pi * (self.radius ** 2)