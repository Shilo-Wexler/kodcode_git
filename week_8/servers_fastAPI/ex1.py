from fastapi import FastAPI

app = FastAPI()

@app.get("/ping")
def get_ping():
    return {'status': 'pong'}

@app.get("/greet/{name}")
def get_greet(name: str):
    return {"message": f"Hello, {name}!"}

