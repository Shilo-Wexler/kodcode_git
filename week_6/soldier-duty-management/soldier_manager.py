"""
Core module for managing soldier operations in the roster system.

This module provides the primary functionalities to interact with the 
soldiers database, including adding new soldiers, removing existing 
ones, and safely retrieving the current list of soldiers.
"""

import copy

from data import all_soldiers
import utils


def add_soldier(soldier_id: int, name: str) -> None:
    """
    Adds a new soldier to the roster system.

    Args:
        soldier_id (int): The unique identifier for the new soldier.
        name (str): The name of the soldier.

    Raises:
        ValueError: If a soldier with the given ID already exists.
        ValueError: If the provided name is invalid or empty.
    """
    if utils.find_soldier_by_id(soldier_id):
        raise ValueError('Error: Soldier already exists')
    
    if not utils.is_valid_name(name):
        raise ValueError('Error: Invalid soldier name')
   
    all_soldiers.append({
        'id': soldier_id,
        'name': name,
        'duties': []
          })


def remove_soldier(soldier_id: int) -> None:
    """
    Removes a soldier from the roster system by their ID.

    Args:
        soldier_id (int): The unique identifier of the soldier to remove.

    Raises:
        KeyError: If a soldier with the given ID does not exist in the system.
    """
    soldier = utils.find_soldier_by_id(soldier_id)

    if not soldier:
        raise KeyError('Soldier does not exist')
    
    all_soldiers.remove(soldier)
 

def get_all_soldiers() -> list:
    """
    Retrieves a deep copy of all soldiers currently in the system.
    
    This ensures that the original data cannot be accidentally modified 
    by the caller.

    Returns:
        list: A deep copy of the all_soldiers list.
    """
    return copy.deepcopy(all_soldiers)

    