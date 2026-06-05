from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

import weapons_managment
from handel_data import load




class Weapon(BaseModel):
    type: str| None = None
    model: str | None = None
    ammo_type: str | None = None
    condition: str | None = None


router = APIRouter()

@router.get('/weapons')
def get_all_weapons() -> list:
    return load()

@router.post('/weapons', status_code=201)
def add (new_weapon: Weapon) -> None:
    try:
        weapons_managment.add_weapon(new_weapon)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=f"{e}")
    except TypeError as e:
        raise HTTPException(status_code=400, detail=f"{e}")
    
@router.get('/weapons/by-condition')
def get_sort_weapons (condition: str) -> list:
    sort_w = weapons_managment.get_weapons_by_condition(con)
    if not sort_w:
        raise HTTPException(status_code=404)
    return sort_w

@router.get('weapons/combat-ready')
def get_combat_ready() -> list:
    return weapons_managment.get_ready()


@router.get('/weapons/{id}')
def get_weapon_by_id(id: int) -> dict:
    try:
        return weapons_managment.get_weapon(id)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=f"{e}")
    

@router.put('/weapons/{id}')
def update (id: int, field: Weapon) -> None:
    try:
        weapons_managment.update_weapon(id, field)
    
    except KeyError as e:
        raise HTTPException(status_code=404, detail=f"{e}")

@router.delete('/weapons/{id}')
def delete (id: int) -> None:
    try:
        weapons_managment.delete_weapon(id)
    
    except KeyError as e:
        raise HTTPException(status_code=404, detail=f"{e}") 
    
