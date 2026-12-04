# Dreamlink mobile app
import tkinter as tk
import hashlib
import random
import sal
# creation and modification of the main window (or first, idk)
### root = tk.Tk()
### root.title('Dreamlink')
### root.geometry('393x873')#resolution size of my phone

# im learning tkinter wait

# functions
def hash_password(pwd, *args): # argumento 'args' a insertar debe ser la posición de la sal en la tupla
    sal_num = args
    if sal_num:
        pwd_hash = hashlib.sha256((pwd+sal[sal_num]).encode('utf-8')).hexdigest()
        return pwd_hash
    else:
        pwd_hash = hashlib.sha256((pwd).encode('utf-8')).hexdigest()
        return pwd_hash
# classes
class User:
    def __init__(self, id_user, email, username, password):
        self.id_user = id_user
        self._email = email
        self._username = username
        self._password = password

    @property
    def email(self): #Getter
        return self._email

    @email.setter
    def email(self, email_add): #Setter
        if not email_add:
            raise ValueError('Email cannot be empty.')
        self._email = email_add

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, uname):
        if not uname:
            raise ValueError('Username cannot be empty.')
        self._username = uname

    @property
    def password(self):
        return self._password

    @password
    def password(self, pwd):
        if not pwd:
            raise ValueError('Password cannot be empty.')
        elif len(pwd)<8:
            raise ValueError('Password cannot contain less than 8 digits.') # wanna make it so that passwords cant be shorter than 8 digits
        self._password = pwd

class Sketch:
    def __init__(self, id_sketch, title_sketch, story, created_date):
        self.id_sketch = id_sketch
        self.title_sketch = title_sketch
        self.story = story
        self.created_date = created_date

class Posted:
    def __init__(self, id_post, title_sketch, tags, story, created_date):
        self.id_post = id_post
        self.title_sketch = title_sketch
        self.story = story
        self.created_date = created_date
        self.tags = tags

# main class

###root.mainloop()