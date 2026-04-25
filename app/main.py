from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Hotel API", version="0.1.0")


class Room(BaseModel):
    id: int
    name: str = Field(min_length=2)
    capacity: int = Field(gt=0, le=10)
    price_per_night: float = Field(gt=0)


ROOMS: list[Room] = [
    Room(id=1, name="Standard Queen", capacity=2, price_per_night=129.0),
    Room(id=2, name="Deluxe King", capacity=3, price_per_night=189.0),
]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/rooms", response_model=list[Room])
def list_rooms() -> list[Room]:
    return ROOMS


@app.post("/rooms", response_model=Room, status_code=201)
def create_room(room: Room) -> Room:
    if any(existing.id == room.id for existing in ROOMS):
        raise HTTPException(status_code=409, detail="Room ID already exists")
    ROOMS.append(room)
    return room
