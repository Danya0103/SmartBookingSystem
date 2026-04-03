from sqlalchemy.orm import Session
import models

class UserRepository:
    def __init__(self, db: Session):
        self.db = db
    def get_user(self, user_id: int):
        return self.db.query(models.User).filter(models.User.id == user_id).first()

class RoomRepository:
    def __init__(self, db: Session):
        self.db = db
    def get_room(self, room_id: int):
        return self.db.query(models.Room).filter(models.Room.id == room_id).first()

class BookingRepository:
    def __init__(self, db: Session):
        self.db = db
    def get_active_bookings_for_room(self, room_id: int):
        return self.db.query(models.Booking).filter(models.Booking.room_id == room_id, models.Booking.status == "active").all()
    def get_user_active_count(self, user_id: int):
        return self.db.query(models.Booking).filter(models.Booking.user_id == user_id, models.Booking.status == "active").count()
    def create(self, data: dict):
        booking = models.Booking(**data)
        self.db.add(booking)
        self.db.commit()
        self.db.refresh(booking)
        return booking
    def cancel(self, booking_id: int):
        booking = self.db.query(models.Booking).filter(models.Booking.id == booking_id).first()
        if booking:
            booking.status = "cancelled"
            self.db.commit()