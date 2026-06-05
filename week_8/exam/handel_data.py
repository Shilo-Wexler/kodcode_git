import json
import os


WEAPONS_FILE = 'weapons.json'


def save_weapone (w: dict) -> None:
    all_weapons = load()

    try:
        all_weapons.append(w)
    except json.JSONDecodeError:
        all_weapons = []

    with open (WEAPONS_FILE, 'w', encoding='utf-8') as f:
        json.dump(all_weapons, f, indent=2, ensure_ascii=False)


def load() -> list:
    try:
        with open (WEAPONS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        return []
    

def save (weapons: list) -> None:
    with open (WEAPONS_FILE, 'w', encoding='utf-8') as f:
        json.dump(weapons, f, indent=2, ensure_ascii=False)
 