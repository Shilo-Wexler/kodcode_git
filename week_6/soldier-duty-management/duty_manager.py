"""
Duties management module for the roster system.

This module provides the core functionalities for handling soldier duties,
including assigning new duties, updating duty statuses, and retrieving 
duty records for specific soldiers.
"""

from data import all_soldiers
import utils


def add_duty_to_soldier(soldier_id: int, duty_name: str, day: str) -> None:
    """
    Assigns a new duty to a specific soldier for a given day.

    The new duty is appended to the soldier's records with a default 
    status of 'pending'.

    Args:
        soldier_id (int): The unique identifier of the soldier.
        duty_name (str): The name of the duty to assign.
        day (str): The day the duty is scheduled for.

    Raises:
        KeyError: If the soldier does not exist in the system.
        ValueError: If the provided day is not an allowed duty day.
        ValueError: If the soldier is already assigned to this duty.
    """
    soldier = utils.find_soldier_by_id(soldier_id)

    if not soldier:
        raise KeyError('Soldier does not exist')
    
    if not utils.is_valid_day(day):
        raise ValueError('Invalid duty day')

    if utils.soldier_has_duty(soldier, duty_name):
        raise ValueError('Duty already assigned')

    soldier['duties'].append({
        'name': duty_name,
        'day': day,
        'status': 'pending'
    })


def update_duty_status(soldier_id: int, duty_name: str, new_status: str) -> None:
    """
    Updates the status of a specific duty for a given soldier.

    Args:
        soldier_id (int): The unique identifier of the soldier.
        duty_name (str): The name of the duty to update.
        new_status (str): The new status to apply to the duty.

    Raises:
        KeyError: If the soldier does not exist in the system.
        KeyError: If the soldier is not assigned to the specified duty.
        ValueError: If the new status is not a valid status.
    """
    soldier = utils.find_soldier_by_id(soldier_id)

    if not soldier:
        raise KeyError('Soldier does not exist')

    if not utils.soldier_has_duty(soldier, duty_name):
        raise KeyError('Duty not found')
    
    if not utils.is_valid_status(new_status):
        raise ValueError('Invalid status')
    
    soldier_duty = utils.find_duty_by_name(soldier['duties'], duty_name)
    soldier_duty['status'] = new_status


def get_soldier_duties(soldier_id: int) -> list:
    """
    Retrieves the list of duties assigned to a specific soldier.

    Args:
        soldier_id (int): The unique identifier of the soldier.

    Returns:
        list: A list of the soldier's assigned duties.

    Raises:
        KeyError: If the soldier does not exist in the system.
    """
    soldier = utils.find_soldier_by_id(soldier_id)

    if not soldier:
        raise KeyError('Soldier does not exist')
    
    return soldier['duties']





