import requests
import fastapi


def get_info(url: str) -> dict:
    response = requests.get(url)
    check_error(response)

    return response.json()


def check_error(response) -> None:
    if response.status_code != 200:
        raise fastapi.HTTPException


def extract_id(user_info: dict) -> str | None:
    return user_info.get('id')


def extract_name(user_info: dict) -> str | None:
    return user_info.get('username')


def short_users_list(users: dict) -> dict:
    return {extract_id(u):extract_name(u) for u in users 
        if None not in (extract_id(u),extract_name(u))}


def add_name_to_post(post: dict, users: dict) -> None:
    post['name'] = users.get(post.get('userId')) or users.get(post.get('id'))
    

def update_posts_with_names(posts: list, users: dict) -> None:
    for p in posts:
        add_name_to_post(p, users)


def get_publishers(posts: list) -> list:
    return [f"{p.get('title')} by {p.get('name')}" for p in posts]


def print_lists(l: list) -> None:
    for item in l:
        print (item)


def main():
    response_users = get_info("https://jsonplaceholder.typicode.com/users")
    response_posts = get_info("https://jsonplaceholder.typicode.com/posts")

    users = short_users_list(response_users)
    update_posts_with_names(response_posts, users)

    publishers = get_publishers(response_posts)
    print_lists(publishers)


if __name__ == "__main__":
    main()



