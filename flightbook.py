# Create a Flight class with seat booking functionality.

class Flight:
    def __init__(self, seats):
        self.seats = seats

    def book_seat(self):
        if self.seats > 0:
            self.seats -= 1
            print("Seat booked successfully")
        else:
            print("No seats available")

    def show_seats(self):
        print("Available seats:", self.seats)

f = Flight(5)

f.book_seat()
f.book_seat()
f.show_seats()