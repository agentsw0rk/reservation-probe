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

    def test_a_cancelled_reservation_is_gone_and_the_room_is_free_again(self):
        reservation = self.service.book("Ada", "101", "2026-12-24", "req-1")
        self.service.cancel(reservation.id)
        self.assertEqual(self.service.reservations_of("Ada"), [])
        # The room can be booked again for the same night.
        rebooked = self.service.book("Bob", "101", "2026-12-24", "req-2")
        self.assertEqual(self.service.reservations_of("Bob"), [rebooked])

    def test_cancelling_an_unknown_id_raises_key_error(self):
        with self.assertRaises(KeyError):
            self.service.cancel(999)


if __name__ == "__main__":
    unittest.main()
