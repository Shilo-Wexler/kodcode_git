import os


def load_tasks(filename: str) -> list:
    if not os.path.exists(filename):
        return []
    
    tasks = []
    headline = ['id', 'status', 'description']

    with open (filename, 'r', encoding='utf-8') as file:

        for task in file:
            task_details = task.strip().split('|')
            tasks.append(dict(zip(headline, task_details)))

    return tasks

    
def save_tasks(filename: str, tasks: list, state: str) -> None:
    with open(filename, state, encoding='utf-8') as file:
        for task in tasks:
            file.write(f"{'|'.join(map(str, task.values()))}\n")


def new_task_id(filename: str) -> int:
    if not os.path.exists(filename):
        return str(1)
    
    with open(filename, 'r', encoding='utf-8') as file:
        return str(1 + sum(1 for _ in file))


def add_task(filename: str, description: str) -> None:
    save_tasks(filename, [{
        'id': new_task_id(filename),
        'status': "PENDING",
        'description': description
        }], 'a')


def complete_task(filename: str, task_id: str) -> None:
    task_index, tasks = find_task(filename, task_id)

    if task_index == -1:
        raise KeyError("Task not exists")
    
    tasks[task_index]['status'] = "COMPLETE"
    save_tasks(filename, tasks, 'w')

    return None


def find_task(filename: str, task_id: str) -> tuple:
    """
    finding a tesk by it's id.

    Args:
        filename: file to look in.
        task_id: key for searching.
    Returns:
        tuple: index if found, -1 otherwyse. and the tasks.
    """
    tasks = load_tasks(filename)
    for i, t in enumerate(tasks):
        if t['id'] == task_id:
            return i, tasks
    return -1, tasks


def list_tasks(filename: str) -> None:
    tasks = load_tasks(filename)
    if not tasks:
        print("you do not have any yet :(")
        return None
    
    for t in tasks:
        print(f"[{'V' if t['status'] == "COMPLETE" else 'x'}]| {t['id']} | {t['description']}")

    return None


def show_menu() -> None:
    print("\n=== TO-DO LIST MANAGER ===")
    print("[1] show tasks")
    print("[2] add task")
    print("[3] mark as done")
    print("[4] show menu")
    print("[5] exit")


def main() -> None:
    FILENAME = 'tasks.txt'
    show_menu()
    while True:
        choice = input("enter your choice:\n")

        if choice == '1':
            list_tasks(FILENAME)

        elif choice == '2':
            desc = input("enter your description:\n")
            add_task(FILENAME, desc)
            print("added succesfully")

        elif choice == '3':
            task_id = input("please enter the tesk id:\n")
            complete_task(FILENAME, task_id)
            print("the task was saved as complete")

        elif choice == '4':
            show_menu()

        elif choice == '5':
            print("goodbye!")
            break

        else:
            print("press 4 to see the menu and try again")

if __name__ == "__main__":

    main()
