from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def details():
    return {"service": "my-api", "Version": "1.0"}


@app.get('/users/admin')
def get_admin():
    return {"role": "admin", "access": "full"}


@app.get("/users/{user_id}")
def get_user_id(user_id):
    return {"user_id": user_id}
