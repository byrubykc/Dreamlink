# Dreamlink mobile app
import tkinter as tk
import hashlib
import random as r
import s
# creation and modification of the main window (or first, idk)
root = tk.Tk()
root.title('Dreamlink')
root.geometry('393x873')#resolution size of my phone
# im learning tkinter wait

# functions
def hash_password(pwd, *args): # argumento 'args'
    pwd_hash = hashlib.sha256((pwd+s[args]).encode('utf-8')).hexdigest()
    return pwd_hash

def validate_login():
    pass

def validate_newAccount(em, un, pw):
    if '@' not in em:
        print('Value submitted is not an email address.')
    elif '.' not in em:
        print('Value submitted is not an email address.')

    if len(un)<5:
        print('Username needs to have at least 5 digits.')
    # numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
    # symbols = ['!', '#', '$', '%', '&', '-', '_', '¿', '?', '*', '+', '~', '=', '¡']
    if len(pw)<8:
        print('Password needs to have at least 8 digits.')
    # for s in symbols:
    #     if s in pw:
    pass

def random():
    s = r.randint(0, 200)
    return s

def validate_email():
    pass

def validate_password():
    pass

"""so then like this functions can be made if someone needs
to change their password or their username, email, etc.
Im thinking of making it like this so that the system
only allows those kinds of actions if its the
owner of the thing that is being changed or modified"""

# classes
class User:
    def __init__(self, id_user, email, username, password):
        self._id_user = id_user
        self._email = email
        self._username = username
        self._password = password

    # getters
    def get_id_user(self):
        return self._id_user

    def get_email(self):
        return self._email

    def get_username(self):
        return self._username

    def get_password(self):
        return self._password

    # setters
    def set_email(self, email):
        self._email = email

    def set_username(self, username):
        self._username = username

class Sketch:
    def __init__(self, id_sketch, title, story, created_date):
        self._id_sketch = id_sketch
        self._title = title
        self._story = story
        self._created_date = created_date

    # getters
    def get_id_sketch(self):
        return self._id_sketch

    def get_title(self):
        return self._title

    def get_story(self):
        return self._story

    def get_created_date(self):
        return self._created_date

    # setters
    def set_title(self, title):
        self._title =title

    def set_story(self, story):
        self._story = story

class Posted:
    def __init__(self, id_post, title, tags, story, created_date):
        self._id_post = id_post
        self._title = title
        self._story = story
        self._created_date = created_date
        self._tags = tags

    # getters
    def get_id_post(self):
        return self._id_post

    def get_title(self):
        return self._title

    def get_story(self):
        return self._story

    def get_created_date(self):
        return self._created_date

    def get_tags(self):
        return self._tags

    # setters
    def set_title(self, title):
        self._title = title

    def set_tags(self, tags):
        self._tags = tags

# main class

root.mainloop()