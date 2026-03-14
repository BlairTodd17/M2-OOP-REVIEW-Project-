from rectangle import Rectangle
from circle import Circle
from square import Square

def main():

    shapes = [
        Rectangle(10,20,"Rectangle_1"),
        Rectangle(20,30,"Rectangle_2"),
        Circle(0,0,4,"Circle_1"),
        Circle(2,3,9,"Circle_2"),
        Square(10,"Square")
    ]

    print("--- Polymorphism check ---")

    for s in shapes:
        print(s.name,"Area =",s.area)

main()