import os
from contextlib import asynccontextmanager

from datetime import date

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import Date, ForeignKey, String, UniqueConstraint, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker

from app.streaks import current_streak, longest_streak

engine = create_engine(os.environ["DATABASE_URL"])
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class Habit(Base):
    __tablename__ = "habits"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

class Completion(Base):
    __tablename__ = "completions"
    __table_args__ = (UniqueConstraint("habit_id", "day"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    habit_id: Mapped[int] = mapped_column(ForeignKey("habits.id"))
    day: Mapped[date] = mapped_column(Date)

class HabitIn(BaseModel):
    name: str


class HabitOut(BaseModel):
    id: int
    name: str
    model_config = {"from_attributes": True}

class CompletionOut(BaseModel):
    id: int
    habit_id: int
    day: date
    model_config = {"from_attributes": True}

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)  # create tables on startup
    yield


app = FastAPI(title="Habit Tracker v2", lifespan=lifespan)


def get_db():
    with SessionLocal() as db:
        yield db


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/habits", response_model=HabitOut)
def create_habit(habit: HabitIn, db: Session = Depends(get_db)):
    row = Habit(name=habit.name)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@app.get("/habits", response_model=list[HabitOut])
def list_habits(db: Session = Depends(get_db)):
    return db.scalars(select(Habit)).all()

@app.post("/habits/{habit_id}/complete", response_model=CompletionOut)
def complete_habit(habit_id: int, db: Session = Depends(get_db)):
    if db.get(Habit, habit_id) is None:
        raise HTTPException(status_code=404, detail="Habit not found")
    today = date.today()
    existing = db.scalars(
        select(Completion).where(Completion.habit_id == habit_id, Completion.day == today)
    ).first()
    if existing:
        return existing  # completing twice in a day changes nothing
    row = Completion(habit_id=habit_id, day=today)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@app.get("/habits/{habit_id}/streak")
def habit_streak(habit_id: int, db: Session = Depends(get_db)):
    if db.get(Habit, habit_id) is None:
        raise HTTPException(status_code=404, detail="Habit not found")
    days = set(db.scalars(select(Completion.day).where(Completion.habit_id == habit_id)))
    return {
        "habit_id": habit_id,
        "current_streak": current_streak(days, date.today()),
        "longest_streak": longest_streak(days),
    }