from basic_shape import BasicShape

class Rectangle(BasicShape):

    def __init__(self, length, width, name):
        super().__init__()
        self.length = length
        self.width = width
        self.name = name
        self.calc_area()

    def calc_area(self):
        self.area = self.length * self.width