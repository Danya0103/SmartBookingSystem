from datetime import timedelta
import schemas


class BookingService:
    def __init__(self, booking_repo, room_repo, user_repo):
        self.booking_repo = booking_repo
        self.room_repo = room_repo
        self.user_repo = user_repo

    def create_booking(self, booking_in: schemas.BookingCreate):
        user = self.user_repo.get_user(booking_in.user_id)
        room = self.room_repo.get_room(booking_in.room_id)

        if not user or not room: raise Exception("Об'єкт не знайдено")
        if not room.is_active: raise Exception("Кімната неактивна")

        # Правила для employee
        if user.role == "employee":
            if (booking_in.end_time - booking_in.start_time) > timedelta(hours=2):
                raise Exception("Employee: ліміт 2 години")
            if self.booking_repo.get_user_active_count(user.id) >= 2:
                raise Exception("Employee: ліміт 2 бронювання")

        # Перевірка конфліктів
        conflicts = self.booking_repo.get_active_bookings_for_room(room.id)
        for b in conflicts:
            if not (booking_in.end_time <= b.start_time or booking_in.start_time >= b.end_time):
                if user.role == "manager":
                    conflict_user = self.user_repo.get_user(b.user_id)
                    if conflict_user.role == "employee":
                        self.booking_repo.cancel(b.id)
                    else:
                        raise Exception("Конфлікт з іншим менеджером")
                else:
                    raise Exception("Кімната вже зайнята")

        return self.booking_repo.create(booking_in.model_dump())