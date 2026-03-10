import math

class ParkingTicket:

    def __init__(self, car, officer, illegal_minutes):
        self.car = car
        self.officer = officer
        self.illegal_minutes = illegal_minutes
        self.fine = self.calculate_fine()

    def calculate_fine(self):

        hours = math.ceil(self.illegal_minutes / 60)

        if hours == 1:
            return 25
        else:
            return 25 + (hours - 1) * 10

    def __str__(self):

        return (
            "PARKING TICKET\n"
            f"Car: {self.car}\n"
            f"Illegal Minutes: {self.illegal_minutes}\n"
            f"Fine: ${self.fine}\n"
            f"Officer: {self.officer.name}"
        )