import unittest

from reservations import ReservationService, RoomTaken


class BookingTest(unittest.TestCase):
    def setUp(self):
        self.service = ReservationService()

    def test_a_free_room_can_be_booked(self):
        reservation = self.service.book("Ada", "101", "2026-12-24", "req-1")
        self.assertEqual(reservation.room, "101")
        self.assertEqual(self.service.reservations_of("Ada"), [reservation])

    def test_a_second_guest_cannot_take_the_same_room_and_night(self):
        self.service.book("Ada", "101", "2026-12-24", "req-1")
        with self.assertRaises(RoomTaken):
            self.service.book("Bob", "101", "2026-12-24", "req-2")

    def test_the_same_room_on_another_night_is_free(self):
        self.service.book("Ada", "101", "2026-12-24", "req-1")
        self.service.book("Bob", "101", "2026-12-25", "req-2")

    def test_a_repeated_request_does_not_book_twice(self):
        first = self.service.book("Ada", "101", "2026-12-24", "req-1")
        again = self.service.book("Ada", "101", "2026-12-24", "req-1")
        self.assertEqual(again, first)
        self.assertEqual(len(self.service.reservations_of("Ada")), 1)

    def test_a_new_request_id_creates_a_new_reservation(self):
        first = self.service.book("Ada", "101", "2026-12-24", "req-1")
        second = self.service.book("Ada", "101", "2026-12-24", "req-2")
        self.assertNotEqual(second, first)
        self.assertEqual(len(self.service.reservations_of("Ada")), 2)


if __name__ == "__main__":
    unittest.main()
