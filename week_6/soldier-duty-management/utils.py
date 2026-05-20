"""
Utility module for managing soldier duties and validations.

This module provides helper functions to search for soldiers and duties,
validate system inputs (such as names, statuses, and days), and verify 
duty assignments within the roster system.
"""

import constants
from data import all_soldiers


def find_soldier_by_id(soldier_id: int) -> dict | None:
    """
    Finds and returns a soldier's data by their ID.

    Args:
        soldier_id (int): The unique identifier of the soldier.

    Returns:
        dict | None: The soldier's data dictionary if found, otherwise None.
    """
    for s in all_soldiers:
        if s['id'] == soldier_id:
            return s
    
    return None


def find_duty_by_name(duties: list, duty_name: str) -> dict | None:
    """
    Finds and returns a duty's data by its name.

    Args:
        duties (list): A list of duty dictionaries to search through.
        duty_name (str): The name of the duty to find.

    Returns:
        dict | None: The duty dictionary if found, otherwise None.
    """
    for d in duties:
        if d['name'] == duty_name:
            return d
       
    return None


def is_valid_status(status: str) -> bool:
    """
    Checks whether the provided status is valid.

    Args:
        status (str): The status string to validate.

    Returns:
        bool: True if the status is valid, False otherwise.
    """
    return status in constants.VALID_STATUSES


def is_valid_name(name: str) -> bool:
    """
    Validates whether the provided name is valid and not empty.

    Args:
        name (str): The name to validate.

    Returns:
        bool: True if the name is valid, False otherwise.
    """
    return bool(name and name.replace(' ', '').isalpha())


def soldier_has_duty(soldier: dict, duty_name: str) -> bool:
    """
    Checks if a soldier is assigned to a specific duty.

    Args:
        soldier (dict): The soldier's data dictionary, containing their assigned duties.
        duty_name (str): The name of the duty to check.

    Returns:
        bool: True if the soldier has the specified duty, False otherwise.
    """
    for d in soldier['duties']:
        if d['name'] == duty_name:
            return True
        
    return False


def is_valid_day(day: str) -> bool:
    """
    Checks whether the provided day is an allowed duty day.

    Args:
        day (str): The name or representation of the day to validate.

    Returns:
        bool: True if the day is valid, False otherwise.
    """
    return day in constants.ALLOWED_DAYS


def to_int(s: str) -> int:
    """
    Safely converts a string input into an integer.

    Args:
        s (str): The string value to convert.

    Returns:
        int: The successfully converted integer.

    Raises:
        ValueError: If the input cannot be converted into a valid number.
    """
    try:
        return int(s)
    except (ValueError , TypeError):
        raise ValueError('Error: Input must be a number.')