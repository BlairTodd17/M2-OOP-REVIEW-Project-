from abc import ABC, abstractmethod

class BasicShape(ABC):

    def __init__(self):
        self.area = 0
        self.name = ""

    @abstractmethod
    def calc_area(self):
        pass