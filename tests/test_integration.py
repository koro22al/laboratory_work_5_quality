"""Интеграционный тест book_room на реальной базе. Допишите тест по TODO ниже."""

from datetime import datetime

import pytest
from sqlalchemy import select
from app.models import Room, Booking
from app.repositories import BookingRepository, RoomRepository
from app.service import book_room

@pytest.mark.integration
def test_bokking_saved_in_postgres(db_session):
    room=Room(name="Тестовая", capacity=4)
    db_session.add(room)
    db_session.flush()
    start=datetime(2030,1,15,10)
    end=datetime(2030,1,15,11)
    
    booking=book_room(
        room.id,"Анна",start,end,
        RoomRepository(db_session),BookingRepository(db_session),
    )
    
    query= select(Booking.room_id,Booking.start_time,Booking.end_time).where(
        Booking.id==booking.id
    )
    row=db_session.execute(query).one()
    assert row.room_id==room.id
    assert row.start_time==start
    assert row.end_time==end