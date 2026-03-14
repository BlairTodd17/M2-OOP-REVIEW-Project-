from rectangle import Rectangle

class Square(Rectangle):

    def __init__(self, side, name):
        super().__init__(side, side, name)
        self.side = side