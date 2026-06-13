from fastapi import FastAPI

app = FastAPI()

@app.get("/a")
def d():
    return {"from": 1}


@app.get("/a")
def c(b: str = "b", c: str = "c"):
    return {"from": 2}
