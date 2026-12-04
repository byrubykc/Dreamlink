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
        self.email = email
        self.username = username
        self.password = password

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