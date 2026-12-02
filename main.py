from fastapi import FastAPI, Query,HTTPException
from data import movie_list
from model import MovieItem, MovieResponse
app = FastAPI(
    title="My Movie Catelog API",
    description="This is a simple read-only Movie Catelog API uilt using FastAPI"
)

@app.get("/")
def root():
    return {"message": "Welcome To a Movie Catelog"}

@app.get("/movies", response_model=MovieResponse)
def get_all_movies(Genre: str | None = Query(None,description="Filter by Romance,Action,Drama,Triller")):
    if Genre:
        filtered = [
            item for item in movie_list 
            if item["Genre"].lower() == Genre.lower()]
        if not filtered:
            raise HTTPException(
                status_code=404,
                detail=f"No movie is available in the list: {Genre}")
        return MovieResponse(count=len(filtered),movies=filtered)
    return MovieResponse(count=len(movie_list),movies=movie_list)


@app.get("/movies/{item_id}",response_model=MovieItem)
def get_movie(item_id: int):
    for item in movie_list:
        if item["id"] == item_id:
            return item
    raise HTTPException(
        status_code=404,
        detail=f"Menu Item with id: {item_id} not found")