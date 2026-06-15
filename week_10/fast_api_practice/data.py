
class MissingFieldError(Exception):
    pass

class IDError(Exception):
    pass



ALL_MOVIRS = []
MOVIE_FIELDS = {'id', 'title', 'year', 'genre', 'available'}


def add_movie(data: dict) -> None:
    keys = set(data.keys())

    keys = set(data.keys())
    if not keys >= MOVIE_FIELDS:
        raise MissingFieldError("Missing required field: %s in: %s", MOVIE_FIELDS - keys, body.keys())
    
    for m in ALL_MOVIRS:
        if m.get('id') == data.get('id'):
            raise IDError("The id already exists for another movie.")
    ALL_MOVIRS.append(data)


def get_all_movies() -> list[dict]:
    return ALL_MOVIRS


def delete_movie_by_id(movie_id) -> None:
    for m in ALL_MOVIRS:
        if m.get('id') == movie_id:
            ALL_MOVIRS.remove(m)
            return
    raise IDError("There is no film to delete.")


def delete_all() -> None:
    global ALL_MOVIRS
    ALL_MOVIRS = []


def get_by_genre(genre) -> dict:
    result = []
    for m in ALL_MOVIRS:
        if m.get('genre') == genre:
            result.append(m)
    return result

