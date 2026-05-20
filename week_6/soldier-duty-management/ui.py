"""
Command Line Interface (CLI) module for the duty roster system.

This module handles all user interactions, including displaying menus,
prompting for user input, calling the appropriate backend logic, 
and displaying formatted results or error messages to the console.
"""

import duty_manager
import soldier_manager
import config
import data
from utils import to_int



def show_menu() -> None:
    """
    Displays the main menu options for the duty roster system to the console.
    """
    print('='*31)
    print('--- Duty Roster System Menu ---')
    print('='*31)
    print('[1] Add a new soldier')
    print('[2] Remove a soldier')
    print('[3] View all soldiers')
    print('[4] Assign a duty to a soldier')
    print('[5] Update a duty status')
    print("[6] View a soldier's duties")
    print('[7] Exit')


def get_user_choice(prompt = '') -> str:
    """
    Prompts the user for input and returns their choice as a string.
    """
    return input(prompt + '\n')


def handle_add_soldier() -> None:
    """
    Handles the user interaction for adding a new soldier.
    
    Prompts the user for a soldier ID and name, attempts to add the 
    soldier to the system, and displays a success or error message.
    """
    soldier_id = get_user_choice('Enter new soldier ID:')
    soldier_name = get_user_choice('Enter new soldier name:')

    try:
        soldier_manager.add_soldier(
            to_int(soldier_id), soldier_name
            )
        print('Soldier added successfully!')
    except ValueError as e:
        print(e)


def handle_remove_soldier() -> None:
    """
    Handles the user interaction for removing a soldier.

    Prompts the user for a soldier ID, attempts to remove the soldier 
    from the system, and displays a success or error message.
    """
    soldier_id = get_user_choice('Enter soldier ID to remove:')

    try:
        soldier_manager.remove_soldier(
            to_int(soldier_id)
        )
        print('Soldier removed successfully!')
    except (KeyError, ValueError) as e:
        print(e)


def handle_view_soldiers() -> None:
    """
    Handles the user interaction for viewing all soldiers.

    Retrieves the list of all soldiers from the system and displays 
    their details (name, ID, and total number of assigned duties). 
    Displays a friendly message if the roster is currently empty.
    """
    soldiers = soldier_manager.get_all_soldiers()

    if not soldiers:
         print("You do not have an army yet :(")
         return
    
    for s in soldiers:
        print(f"""
        Soldier: {s['name']},
            ID- {s['id']},
            Has- {len(s['duties'])} duties.
              """)
        

def handle_add_duty() -> None:
    """
    Handles the user interaction for assigning a new duty to a soldier.

    Prompts the user for a soldier ID, duty name, and day. Attempts to 
    assign the duty using the duty manager and displays a success message 
    or appropriate error if the input or action is invalid.
    """
    soldier_id = get_user_choice('Enter soldier ID to assign duty:')
    duty_name = get_user_choice('Enter duty name:')
    day = get_user_choice('Enter duty day:')

    try:
        duty_manager.add_duty_to_soldier(
            to_int(soldier_id),duty_name, day
        )
        print('Duty assigned successfully!')
    except (ValueError, KeyError) as e:
        print(e)


def handle_update_duty_status() -> None:
    """
    Handles the user interaction for updating the status of a specific duty.

    Prompts the user for a soldier ID, duty name, and the new status. 
    Attempts to update the duty status in the system and displays a success 
    message or an error if the input or action is invalid.
    """
    soldier_id = get_user_choice('Enter soldier ID:')
    duty_name = get_user_choice('Enter duty name to update:')
    new_status = get_user_choice('pending/completed/missed')

    try:
        duty_manager.update_duty_status(
            to_int(soldier_id), duty_name, new_status
        )
        print('Duty status updated successfully!')
    except (ValueError, KeyError) as e:
        print(e)


def handle_view_soldier_duties() -> None:
    """
    Handles the user interaction for viewing a specific soldier's duties.

    Prompts the user for a soldier ID, retrieves their assigned duties, 
    and displays them in a formatted list. Displays a specific message 
    if the soldier currently has no duties.
    """
    soldier_id = get_user_choice('Enter soldier ID:')
    soldier_duties = []

    try:
        soldier_duties = duty_manager.get_soldier_duties(
            to_int(soldier_id)
        )
    except (KeyError, ValueError) as e:
        print(e)
        return
    
    if not soldier_duties:
        print('This soldier currently has no assigned duties.')

    for d in soldier_duties:
        print(f"Duty: {d['name']}\tDay: {d['day']}\tStatus: {d['status']}")


MENU_ACTIONS = {
    '0': show_menu,
    '1': handle_add_soldier,
    '2': handle_remove_soldier,
    '3': handle_view_soldiers,
    '4': handle_add_duty,
    '5': handle_update_duty_status,
    '6': handle_view_soldier_duties
}


def admin_rule() -> None:
    """
    Handles the initial admin authentication and data loading process.

    Prompts the user to log in as an administrator. If the correct password 
    is provided, it allows the admin to load an existing backup file into 
    the system before the main menu is displayed.
    """
    def is_admin() -> bool:
        user_rule = get_user_choice('Login as Admin? (y/n)')

        if user_rule != 'y':
            return False
    
        password = get_user_choice('Enter admin password:')
        return password == config.ADMIN_PASSWD
    if is_admin():
        file = get_user_choice('Enter backup file name to load (e.g., backup.json):')
        data.load_data(file)

    return None


def run_app() -> None:
    """
    Main application loop for the Duty Roster System.

    Displays the main menu, prompts the user for their choice, and routes 
    the request to the appropriate handler function using dictionary dispatch.
    Runs continuously until the user chooses to exit.
    """
    admin_rule()

    MENU_ACTIONS['0']()

    while True:
        user_choice = get_user_choice('Enter your choice (1-7):')

        if user_choice == '7':
            print('Exiting Duty Roster System. Goodbye!')
            break
        try:
            MENU_ACTIONS[user_choice]()
        except KeyError:
            print('Invalid choice. Enter 0 to see the menu again.')
    

def handle_save_change() -> None:
    """
    Handles the user interaction for saving system data to a file.

    Prompts the user to enter a desired filename for the backup. Once provided, 
    it delegates the actual file writing operation to the data module's save_data function.
    """
    file_name = get_user_choice('Enter backup file name:')
    data.save_data(file_name)