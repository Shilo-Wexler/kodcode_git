from fastapi import FastAPI

app = FastAPI()

@app.get("/calc/{a}/{op}/{b}")
def calc(a: int, op: str, b: int):
    if op == '+':
        return {"operation": op, "result": a + b}
    if op == '-':
        return {"operation": op, "result": a - b}
    if op == '*':
        return {"operation": op, "result": a * b}
    if b != 0:
        return {"operation": op, "result": a / b}