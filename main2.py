
from pyscript import display, document
from js import window

def username_verification(e):
    document.getElementById('output').innerHTML = ' '

    username = document.getElementById('username').value
    username_length = len(username)

    if username_length < 7:
        display(f'Your username is too short. Add at least {7 - username_length} more character/s to proceed.', target='output')
    else:
        return(True)


def password_verification(e):
    document.getElementById('output').innerHTML = ' '

    password = document.getElementById('password').value
    password_length = len(password)
    password_has_number = any(char.isdigit() for char in password)
    password_has_letter = any(char.isalpha() for char in password)
    password_has_special = any(not char.isalnum() for char in password)

    #Added special characters hehehe
    if password_length < 10:
        display(f'Your password is too short. Add at least {10 - password_length} more character/s to proceed.', target='output')
    elif not password_has_letter:
        display(f'Your password needs at least one letter.', target='output')
    elif not password_has_number:
        display(f'Your password needs at least one number.', target='output')
    elif not password_has_special:
        display("Your password needs at least one special character (!, @, #, etc).", target="output")
    else:
        return(True)


def account_creation(e):
    document.getElementById('output').innerHTML = ' '

    if username_verification(e) == True and password_verification(e) == True:
        display(f'Yay! You have an account now! Log in now.', target='output')
        window.location.href = "index.html"
    else:
        display(f'Try again', target='output')