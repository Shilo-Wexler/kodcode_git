import requests
import fastapi

def safe_get(url: str) -> dict | None:

    response = requests.get(url)

    if response.status_code == 404:
        return None
    
    if response.status_code != 200:
        raise fastapi.HTTPException(response.status_code)
    
    return response.json()
    
