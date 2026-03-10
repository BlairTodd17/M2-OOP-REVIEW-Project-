from parked_car import ParkedCar
from parking_meter import ParkingMeter
from police_officer import PoliceOfficer


def main():

    car = ParkedCar("Toyota", "Camry", "Red", "XYZ123", 70)

    meter = ParkingMeter(60)

    officer = PoliceOfficer("John Smith", "1234")

    ticket = officer.inspect_car(car, meter)

    if ticket:
        print(ticket)
    else:
        print("Car is legally parked.")


main()