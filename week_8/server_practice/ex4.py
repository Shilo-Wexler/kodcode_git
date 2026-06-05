from ex3 import router
from fastapi import FastAPI


app = FastAPI()
app.include_router(router)


