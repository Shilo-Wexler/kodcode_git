from fastapi import FastAPI, HTTPException

import rectangle, circle, hexagon, triangle
from shape_manager import ShapeManager
from shape import Shape


app = FastAPI()
manager = ShapeManager()

@app.get("/shapes")
def get_all() -> list:
    return manager.get_all_shapes()


@app.post("/shapes")
def add_shape(body: dict) -> None:
    try:
        new_shape = Shape.recreate_shape_from_dict(body)
        manager.create_shape(new_shape)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=e)


@app.get("/shapes/total-area")
def get_areas_sum() -> dict:
    return {"areas_sum": manager.get_total_area()}


@app.put("/shapes/{id}")
def update_shape_data(id: int, body: dict) -> None:
    try:
        manager.update_shape(id, body)
    except (TypeError, ValueError, KeyError) as e:
        raise HTTPException(status_code=404, detail=e)


@app.delete("/shapes/{id}")
def remove_shape(id: int) -> None:
    try:
        manager.delete_shape(id)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=e)

@app.get("/shapes/{id}")
def shape_by_id(id: int = 1) -> dict:
    try:
        return manager.find_shape_by_id(id).to_dict()
    except KeyError as e:
        raise HTTPException(status_code=404, detail=e)


