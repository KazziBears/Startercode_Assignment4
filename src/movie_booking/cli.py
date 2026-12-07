"""Command line entry point: ``movie-booking`` (or ``python -m movie_booking``)."""
import argparse
import sys

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def build_parser():
    p = argparse.ArgumentParser(
        prog="movie-booking",
        description="Book movie tickets and enforce the booking business rules.",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    p.add_argument("--title", default="The Batman", help="movie title")
    p.add_argument("--seats", type=int, default=20, help="available seats")
    p.add_argument("--name", default="John", help="customer name")
    p.add_argument("--age", type=int, default=25, help="customer age")
    p.add_argument("--tickets", type=int, default=2, help="tickets to book")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    movie = Movie(args.title, args.seats)
    customer = Customer(args.name, args.age)
    result = BookingSystem().book_ticket(customer, movie, args.tickets)
    print(f"Movie    : {movie.title}")
    print(f"Customer : {customer.name} (age {customer.age})")
    print(f"Request  : {args.tickets} ticket(s), {args.seats} seat(s) available before")
    print(f"Result   : {'SUCCESS' if result['success'] else 'REJECTED'} - {result['message']}")
    print(f"Seats remaining: {movie.available_seats}")
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
