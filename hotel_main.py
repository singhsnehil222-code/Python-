# hotel_main.py
import datetime
from hotel_class import Room, Booking, Hotel
from booking_manager import (
    generate_booking_id,
    print_room_status,
    print_booking_details,
    save_room_status,
    save_booking,
    show_occupancy_chart
)

def parse_date(prompt):
    while True:
        try:
            date_str = input(prompt + " (YYYY-MM-DD): ")
            return datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date format.")


def main():
    rooms = [
        Room(101, "Standard", 3000, "avaliable"),
        Room(102, "Standard", 3000, "occupied"),
        Room(103, "Standard", 3000, "available"),
        Room(104, "Standard", 3000, "occupied"),

        Room(201, "Deluxe", 5000, "available"),
        Room(202, "Deluxe", 5000, "available"),
        Room(203, "Deluxe", 5000, "occupied"),

        Room(301, "Suite", 8000, "occupied"),
        Room(302, "Suite", 8000, "available"),
    ]

    hotel = Hotel(rooms)
    print_room_status(rooms)

    print("enter booking details")
    guest = input("enter guest name: ")

    while True:
        room_type = input("enter room type (Standard/Deluxe/Suite): ").capitalize()
        if room_type in ["Standard", "Deluxe", "Suite"]:
            break

    check_in = parse_date("enter check-in date")
    check_out = parse_date("enter check-out date")

    nights = (check_out - check_in).days
    if nights <= 0:
        print("invalid stay duration")
        return

    room = hotel.get_available_room(room_type)
    if not room:
        print(f"No {room_type} rooms available.")
        return

    room.status = "OCCUPIED"

    calculate_total = lambda rate, nights: rate * nights
    total = calculate_total(room.rate, nights)

    booking = Booking(
        generate_booking_id(),
        guest,
        room,
        check_in,
        check_out,
        nights,
        total
    )

    total_rooms, occupied_rooms = hotel.occupancy_stats()

    save_room_status(rooms)
    save_booking(booking)

    print_room_status(rooms)
    print_booking_details(booking, total_rooms, occupied_rooms)

    show_occupancy_chart(total_rooms, occupied_rooms)


if __name__ == "__main__":
    main()
