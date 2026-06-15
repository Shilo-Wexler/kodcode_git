from fastapi import APIRouter, HTTPException

import data
from data import MissingFieldError, IDError


router = APIRouter()


@router.post("/movies", status_code=201)
def add_movie(body: dict) -> None:
    try:
        data.add_movie(body)
    except IDError as e:
        raise HTTPException(status_code=409, detail=f"{e}")
    except MissingFieldError as e:
        raise HTTPException(status_code=422, detail=f"{e}")
    

@router.get("/movies")
def get_movies() -> list:
    return data.get_all_movies()


@router.get("/movies/search/genre")
def get_by_genre(genre: str) -> list[dict]:
    pass


@router.patch("/movies/{movie_id}")
def update_name(movie_id: int, movie_name: str) -> None:
    pass

    
@router.delete("/movies")
def delete_all() -> None:
    data.delete_all()


@router.delete("/movies/{movie_id}")
def delete_movie_by_id(movie_id: int) -> None:
    try:
        data.delete_movie_by_id(movie_id)
    except IDError as e:
        raise HTTPException(status_code=404, detail=f"{e}")