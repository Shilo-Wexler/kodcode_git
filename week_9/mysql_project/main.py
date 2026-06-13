from fastapi import FastAPI, HTTPException, Query
import db
import setup



app = FastAPI()

@app.post("/setup")
def run_setup():
    setup.create_db()
    return {"status": "setup triggered"}


@app.get("/schema")
def get_schema():
    columns = db.get_schema()
    return {"columns": columns}


@app.get("/soldiers")
def get_all_soldiers():
    return db.get_all_soldier()

@app.post("/soldiers", status_code=201)
def add_new_soldier(body: dict):
    s_id = db.add_solder(body.get('name'), body.get('rank'), body.get('unit'))
    return {"id": s_id}

@app.delete("/soldiers/{id}")
def delete_sildier(id: int) -> dict:
    db.delete(id)
    return {"status": "done"}



@app.get("/messages")
def get_all_messages():
    return db.get_messages()

@app.get("/messages/classification/{level}")
def get_by_classification(level):
    return db.sort_by_classification(level)


@app.get("/messages/unit/{unit_name}")
def messeges_by_unit(unit_name):
    return db.get_messages_by_unit(unit_name)


@app.get("/messages/{message_id}")
def get_message(message_id: int):
    return db.get_message_by_id(message_id)


@app.patch("/messages/{message_id}")
def update_messege_by_id(message_id, body: dict):
    return db.update_message(message_id, body)


@app.delete("/messages/{message_id}")
def update(message_id):
    return db.delete_message_by_id(message_id)


@app.post("/messages",status_code=201)
def add(body: dict):
    try: 
        db.add_message(body)
    except TypeError as e:
        raise HTTPException(status_code=422, detail=f"{e}")


@app.get("/soldiers")
def soldiers_by_rank(
    rank: str | None = Query(default=None),
    sort: str = Query(default='asc')
        ) -> list:
    
    if rank:
        return {"soldierws": db.get_soldiers_by_rank(rank)}
    return {"soldierws": db.get_all_soldier()}


