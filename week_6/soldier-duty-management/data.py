"""
Data Storage module for the Duty Roster System.

This module handles the persistence of system data, allowing the application 
to save current states to a JSON file and load them back into memory.
"""

import json

# Global list to store all soldiers in the system
all_soldiers = []


def save_data(file_name: str) -> None:
    """
    Saves the system's data to a JSON file.

    Args:
        file_name (str): The base name of the file (without extension) 
                         where the data will be saved.
    """
    file_name += '.json'

    with open(file_name, 'w') as f:
        json.dump(all_soldiers, f)
    print('Data saved successfully!')


def load_data(full_file_name: str) -> None:
    """
    Loads the system's data from a specified JSON file.

    Replaces the current system data with the data parsed from the file.
    Handles errors gracefully if the file is missing, unreadable, or corrupted.

    Args:
        full_file_name (str): The full name of the file (including extension) to load.
    """
    global all_soldiers

    try:
        with open(full_file_name, 'r') as f:
            all_soldiers = json.load(f)
            print('Data loaded successfully!')
    except (
        FileNotFoundError, PermissionError, json.JSONDecodeError
        ) as e:
        print(e)
