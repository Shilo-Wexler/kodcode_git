"""
Entry point for the Duty Roster System.

This module acts as the main runner for the application. It orchestrates 
the program's lifecycle by starting the user interface loop and ensuring 
that teardown processes (like saving data) are executed before the program terminates.
"""

import ui

def main() -> None:
    """
    Main execution function.

    Triggers the main application loop. Once the user chooses to exit 
    and the loop terminates, it calls the save handler to allow the user 
    to persist their data before closing.
    """
    ui.run_app()
    ui.handle_save_change()


if __name__ == '__main__':
    main()