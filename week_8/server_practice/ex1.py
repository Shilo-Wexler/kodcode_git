import logging
from fastapi import APIRouter
from pydantic import BaseModel


FILE_LOG_NAME = 'data.log'
FILE_STUDENTS = 'students.txt'

class Student(BaseModel):
    name: str
    age: int

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
formmatter = logging.Formatter("%(message)s | %(name)s | %(levelname)s")
handler = logging.FileHandler(FILE_LOG_NAME)
handler.setFormatter(formmatter)
logger.addHandler(handler)


router = APIRouter()

students = ['yosi', 'eliahu']

@router.get('/students')
def get_students() -> list:
    logger.debug("user got list of students")
    return students


@router.post('/students', status_code=201)
def add_student(new_s: Student) -> dict:
    logger.info('adding a new student %s', new_s)
    students.append(new_s)
    return {"massage": "student added successfully"}


