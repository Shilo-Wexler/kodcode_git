from fastapi import FastAPI

app = FastAPI()

grades = {
"1": {"name": "Moshe", "grade": 88},
"2": {"name": "Yaakov", "grade": 75},
"3": {"name": "David", "grade": 92},
}

@app.get("/students")
def get_students():
    return grades


@app.get("/students/top")
def get_student():
    return max(grades.values(), key=lambda x: x.get('grade'))


@app.get("/students/average")
def get_average():
    return sum([s.get('grade') for s in grades.values()]) / len (grades)


@app.get("/students/{student_id}")
def get_student(student_id):
    return grades.get(student_id)

