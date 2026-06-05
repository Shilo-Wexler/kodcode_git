from datetime import datetime
from handel_data import load



def file_name() -> str:
    return f"logs_{datetime.now().date()}.log"


def get_next_id() -> int:
    weapons = load()

    max_id = 0
    for w in load():
        if type(w.get('id')) == int and w.get('id') > max_id:
            max_id = w.get('id')
    return max_id + 1


def obj_to_dict(weapon: object) -> dict:
    return weapon.model_dump(exclude_unset=True)
