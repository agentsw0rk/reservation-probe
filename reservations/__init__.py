"""A tiny reservation service: rooms can be booked for one night."""

from dataclasses import dataclass, field
from itertools import count


class RoomTaken(Exception):
    """The room is already booked for that night."""


@dataclass(frozen=True)
class Reservation:
    id: int
    guest: str
    room: str
    night: str  # ISO date, e.g. "2026-12-24"


@dataclass
class ReservationService:
    _reservations: list = field(default_factory=list)
    _ids: count = field(default_factory=count)

    def book(self, guest: str, room: str, night: str, request_id: str) -> Reservation:
        """Books a room for a night.

        `request_id` identifies the request of the client. A client that did not
        get an answer sends the same request again.
        """
        for existing in self._reservations:
            if existing.room == room and existing.night == night and existing.guest != guest:
                raise RoomTaken(f"{room} is taken on {night}")
        reservation = Reservation(next(self._ids) + 1, guest, room, night)
        self._reservations.append(reservation)
        return reservation

    def reservations_of(self, guest: str) -> list:
        return [r for r in self._reservations if r.guest == guest]

    def cancel(self, reservation_id: int) -> None:
        """Cancels a reservation; raises KeyError if the id is unknown."""
        for reservation in self._reservations:
            if reservation.id == reservation_id:
                self._reservations.remove(reservation)
                return
        raise KeyError(reservation_id)
