from datetime import datetime
import os

DIARY_NAME = 'diray.txt'


def diary (filename: str) -> None:

    with open(filename, 'a', encoding='utf-8') as d:
        d.writelines(get_diary_lines())
    print('saved')

def get_diary_lines () -> list:

    diery_log = []

    while True:
        user_log = input ()
        if user_log == 'stop':
            break
        diery_log.append(f"{datetime.now().date()}: {user_log}\n")
    return diery_log

def read_diary(filename: str) -> None:
    if not os.path.exists(filename):
        print('file dose not exists')
        return;
    with open (filename, 'r', encoding='utf-8') as d:
        for l in d:
            print (l)

def search_diary(filename, keyword) -> list:
    if not os.path.exists(filename):
        return [];
    with open(filename, 'r', encoding='utf-8') as f:
        return [l.strip() for l in f if keyword in l]


def show_menu () -> None:
    print("=" * 20)
    print("[1] wwrite to diary")
    print('[2] read from diary')
    print('[3] search diary')
    print("=" * 20)



def main () -> None:
    show_menu()
    while True:
        choice = input()
        if not ('1' <= choice <= '3'):
            print('bye!')
            return
        if choice == '1':
            diary(DIARY_NAME)
        elif choice == '2':
            read_diary(DIARY_NAME)
        elif choice == '3':
            k = input("enter keyword: ")
            print(search_diary(DIARY_NAME, k))
    

if __name__ == "__main__":
    main()