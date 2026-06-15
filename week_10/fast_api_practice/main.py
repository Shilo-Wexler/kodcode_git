from fastapi import FastAPI

from routers.movies import router


app = FastAPI()

app.include_router(router=router, prefix='', tags=['Movies'])

