# hotel_class.py
class Room:
    def __init__(self, room_id, room_type, rate, status="AVAILABLE"):
        self.room_id = room_id
        self.room_type = room_type
        self.rate = rate
        self.status = status

    def is_available(self):
        return self.status == "AVAILABLE"


class Booking:
    def __init__(self, booking_id, guest_name, room, check_in, check_out, nights, total):
        self.booking_id = booking_id
        self.guest_name = guest_name
        self.room = room
        self.check_in = check_in
        self.check_out = check_out
        self.nights = nights
        self.total = total


class Hotel:
    def __init__(self, rooms):
        self.rooms = rooms

    def get_available_room(self, room_type):
        for room in self.rooms:
            if room.room_type == room_type and room.is_available():
                return room
        return None

    def occupancy_stats(self):
        total = len(self.rooms)
        occupied = sum(1 for r in self.rooms if not r.is_available())
        return total, occupied
