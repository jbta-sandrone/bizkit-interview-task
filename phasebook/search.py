from flask import Blueprint, request

from .data.search_data import USERS


bp = Blueprint("search", __name__, url_prefix="/search")


@bp.route("")
def search():
    return search_users(request.args.to_dict()), 200


def search_users(args):
    """Search users database

    Parameters:
        args: a dictionary containing the following search parameters:
            id: string
            name: string
            age: string
            occupation: string

    Returns:
        a list of users that match the search parameters
    """

    if not args:
        return USERS

    results = []
    added_user_ids = set()

    def add_user(user):
        if user["id"] not in added_user_ids:
            results.append(user)
            added_user_ids.add(user["id"])

    user_id = args.get("id")
    if user_id is not None:
        for user in USERS:
            if user["id"] == user_id:
                add_user(user)
                break

    name = args.get("name")
    if name is not None:
        name = name.lower()
        for user in USERS:
            if name in user["name"].lower():
                add_user(user)

    age = args.get("age")
    if age is not None:
        try:
            target_age = int(age)
            for user in USERS:
                if target_age - 1 <= user["age"] <= target_age + 1:
                    add_user(user)
        except ValueError:
            pass

    occupation = args.get("occupation")
    if occupation is not None:
        occupation = occupation.lower()
        for user in USERS:
            if occupation in user["occupation"].lower():
                add_user(user)

    return results
