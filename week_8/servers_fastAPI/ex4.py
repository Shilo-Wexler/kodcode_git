from fastapi import FastAPI
from datetime import datetime

a = FastAPI()

@a.get("/status")
def get_time():
    return {"date": f"{datetime.now()}"}