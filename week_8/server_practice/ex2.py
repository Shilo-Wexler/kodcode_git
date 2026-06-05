from fastapi import FastAPI
import ex1



app = FastAPI()

app.include_router(ex1.router)