# Application Driver for acceptance tests.

from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    def given_movie_with_available_seats(self, seats, title="The Batman"):
        self.create_movie(title, seats)

    def given_customer_aged(self, age, name="Alex"):
        self.create_customer(name, age)

    def when_customer_books(self, tickets):
        return self.book_tickets(tickets)

    def then_booking_is_successful(self):
        assert self.result is not None, "no booking was attempted"
        assert self.result["success"] is True, f"expected success, got: {self.result}"

    def then_booking_is_rejected(self, reason=None):
        assert self.result is not None, "no booking was attempted"
        assert self.result["success"] is False, f"expected rejection, got: {self.result}"
        if reason is not None:
            assert reason.lower() in self.result["message"].lower(), (
                f"expected reason containing {reason!r}, got {self.result['message']!r}"
            )

    def then_available_seats_are(self, expected):
        actual = self.movie.available_seats
        assert actual == expected, f"expected {expected} seats remaining, found {actual}"
