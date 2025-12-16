import datetime
import random
import csv
import matplotlib.pyplot as plt

def confirmation_decorator(func):
    def wrapper(*args, **kwargs):
        print("\n--- booking confirmed ---\n")
        return func(*args, **kwargs)
    return wrapper


def generate_booking_id():
    year = datetime.date.today().year
    rand = random.randint(0, 9999)
    return f"BK-{year}-{rand:04d}"


def save_room_status(rooms):
    with open("hotel_status.txt", "w") as f:
        for r in rooms:
            f.write(f"{r.room_id},{r.room_type},{r.status}\n")


def save_booking(booking):
    with open("bookings.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            booking.booking_id,
            booking.guest_name,
            booking.room.room_id,
            booking.room.room_type,
            booking.check_in,
            booking.check_out,
            booking.nights,
            booking.total
        ])


def print_room_status(rooms):
    print("\nhotel booking system\n")
    today = datetime.date.today().isoformat()
    print(f"current room status ({today}):\n")

    groups = {"Standard": [], "Deluxe": [], "Suite": []}
    for r in rooms:
        groups[r.room_type].append(r)

    for room_type, room_list in groups.items():
        if room_list:
            rate = room_list[0].rate
            print(f"{room_type.upper()} ROOMS ({rate:,}/night):")
            for r in room_list:
                print(f"- Room {r.room_id}: {r.status}")
            print()


@confirmation_decorator
def print_booking_details(booking, total_rooms, occupied_rooms):
    occupancy = (occupied_rooms / total_rooms) * 100

    print("new occupency:")
    print(f"guest: {booking.guest_name}")
    print(f"room type: {booking.room.room_type}")
    print(f"check-in: {booking.check_in}")
    print(f"check-out: {booking.check_out}")
    print(f"duration: {booking.nights} nights\n")

    print(f"selected room: {booking.room.room_id}")
    print(f"total charge: {booking.total:,}")
    print(f"confirmation number: {booking.booking_id}\n")

    print(f"occuppency Rate: {occupancy:.1f}% ({occupied_rooms}/{total_rooms} rooms occupied)")


def show_occupancy_chart(total, occupied):
    labels = ["taken", "Available"]
    sizes = [occupied, total - occupied]

    plt.figure()
    plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)
    plt.title("hotel room occupancy")
    plt.show()
