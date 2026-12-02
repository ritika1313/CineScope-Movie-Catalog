from pydantic import BaseModel

class MovieItem(BaseModel):
    id: int
    Movie: str
    Genre: str
    Rating: float
    Price: int

class MovieResponse(BaseModel):
    status: str = "success"
    count: int
    movies: list[MovieItem]

