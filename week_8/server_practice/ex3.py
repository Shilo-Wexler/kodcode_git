import logging
import json
import os
from fastapi import APIRouter
from pydantic import BaseModel

FILE = 'data.json'

class Student (BaseModel):
    name: str
    age: int

router = APIRouter()

@router.post("/students")
def add(new_student: Student) -> None:
    save(new_student)
    return {'status': 'added successfully'}


def save(s: Student) -> None:

    if not os.path.exists(FILE):
        with open (FILE, 'w', encoding='utf-8') as f:
            json.dump([], f, indent=2, ensure_ascii=False)
        
    with open (FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    data.append(s.__dict__)

    with open (FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)









    




