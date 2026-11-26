VALID_LOGIN = [
    {
        "username": "standard_user",
        "password": "secret_sauce"
    }
]

INVALID_LOGIN = [
    {
        "username": "wrong_user",
        "password": "wrong_password"
    },
    {
        "username": "standard_user",
        "password": "wrong_password"
    },
    {
        "username": "wrong_user",
        "password": "secret_sauce"
    }
]