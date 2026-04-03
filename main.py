from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, repositories, services, database

models.Base.metadata.create_all(bind=database.engine)
app = FastAPI()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/bookings", response_model=schemas.BookingOut)
def create_booking(booking_in: schemas.BookingCreate, db: Session = Depends(get_db)):
    service = services.BookingService(
        repositories.BookingRepository(db),
        repositories.RoomRepository(db),
        repositories.UserRepository(db)
    )
    try:
        return service.create_booking(booking_in)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))