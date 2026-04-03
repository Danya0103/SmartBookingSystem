from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)
db = SessionLocal()

if not db.query(models.User).first():
    db.add_all([
        models.User(name="Ivan (Manager)", role="manager"),
        models.User(name="Petro (Employee)", role="employee"),
        models.Room(name="Meeting Room 1", capacity=10, is_active=True),
        models.Room(name="Storage", capacity=2, is_active=False)
    ])
    db.commit()
    print("Дані додано!")