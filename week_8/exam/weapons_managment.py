
import logging

import handel_data
import utils


# logger = logging.getLogger(__name__)
# logger.setLevel(logging.DEBUG)

# formatter = logging.Formatter(
#         '%(massage)s | %(name)s | %(levelname)s')
# handler = logging.FileHandler(file_name(), encoding='utf-8')
# handler.setFormatter(formatter)

# logger.addHandler(handler)




def get_weapon (id: int) -> dict:
    all_weapons = handel_data.load()

    for w in all_weapons:
        if w.get('id') == id:
            return w
    
    raise KeyError('id not found')


def add_weapon (new_w: object) -> None:
    conditions = {
        'new', 'good', 'damaged', 'critical'
    }
    new_weapon = utils.obj_to_dict(new_w)

    if new_weapon.get("condition") not in conditions:
        raise ValueError(f"not a valid option {new_w.get("condition")}")
    
    if len(new_weapon.keys()) < 4:
        raise TypeError(f"not a valid keys {new_weapon.keys()}")
    
    new_weapon['id'] = utils.get_next_id()
    handel_data.save(new_weapon)


def update_weapon (w_id: int, filed: object) -> None:
    all_weapons = handel_data.load()
    w = get_weapon(w_id)
    all_weapons.remove(w)
    dict_filed = utils.obj_to_dict(filed)

    for k, v in dict_filed.items():
        w[k] = v
    all_weapons.append(w)

    handel_data.save(all_weapons)


def delete_weapon (w_id: int) -> None:
    weapons = handel_data.load()
    weapon = get_weapon(w_id)
    weapons.remove(weapon)
    handel_data.save(weapons)


def get_weapons_by_condition (condition: str) -> list:
    all_weapons = handel_data.load()

    return [w for w in all_weapons if w['condition'] == condition]


def get_ready () -> list:
    all_weapons = handel_data.load()

    ready = {'new', 'good'}
    return [w for w in all_weapons if w['condition'] in ready]
 





