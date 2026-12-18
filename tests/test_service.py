"""Доменные тесты book_room. Допишите тесты по TODO ниже."""

from datetime import datetime

import pytest

from app.service import book_room

pytestmark = pytest.mark.unit
def at(hour, minute=0):
    return datetime(2030,1,15,hour,minute)
def test_booking_is_added(room,fake_rooms, fake_bookings):
    booking=book_room(room.id,"Анна",at(10),at(11),fake_rooms,fake_bookings)
    
    assert fake_bookings.added == [booking]
    assert booking.room_id == room.id
    assert booking.organizer == "Анна"
    assert booking.start_time == at(10)
    assert booking.end_time == at(11)
    
def test_missing_room(fake_rooms, fake_bookings):
    before=  fake_bookings.added.copy()
    with pytest.raises(LookupError):
        book_room(999,"Анна", at(10),at(11),fake_rooms,fake_bookings)
    assert fake_bookings.added ==before
    
@pytest.mark.parametrize(
    "start, end, conflict",
    [
        (at(9),at(10),False),
        (at(11),at(12),False),
        (at(10,30),at(11,30),True),
        (at(9,30),at(10,30),True),
        (at(10),at(11),True),
        (at(10,15),at(10,45),True),
        (at(10),at(10,30),True),
        (at(10,30),at(11),True),
        (at(9),at(10,1),True),
        (at(10,59),at(12),True), 
    ],
)
def test_booking_boundaries(start,end,conflict,room,fake_rooms,fake_bookings):
    book_room(room.id,"Анна",at(10),at(11),fake_rooms, fake_bookings)
    before=fake_bookings.added.copy()
    if conflict:
        with pytest.raises(ValueError):
            book_room(room.id,"Борис", start,end,fake_rooms,fake_bookings)
        assert fake_bookings.added==before
    else:
        booking=book_room(room.id,"Борис",start,end, fake_bookings, fake_bookings)
        assert fake_bookings.added==[*before,booking]
        assert (booking.start_time, booking.end_time)==(start,end)