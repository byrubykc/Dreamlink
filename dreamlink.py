# Dreamlink mobile app
import tkinter as tk
import hashlib
import random
import salt
# creation and modification of the main window (or first, idk)
root = tk.Tk()
root.title('Dreamlink')
root.geometry('393x873')#resolution size of my phone
root.resizable(width=False, height=False)

# functions
def hash_password(pwd, *args): # argumento 'args' a insertar debe ser la posición de la sal en la tupla
    sal_num = args
    if sal_num:
        pwd_hash = hashlib.sha256((pwd+salt[sal_num]).encode('utf-8')).hexdigest()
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
# im learning tkinter wait
# the color is just to know where the frame is
class App(tk.Frame):
    def c_quitButton(self):
        self.quit_button = tk.Button(self, text='x', command=self.quit, justify='center')
        self.quit_button.pack()
        self.quit_button.grid()

    def Signin():
        signin = tk.Frame(App, bg="#bed2d7")
        tk.Label(signin, text='Sign in', anchor='n')
        get_email = tk.Entry(signin, bd=1)
        get_email.grid(row=1, column=0)
        signin.grid()


Dreamlink = App(root)

Dreamlink.mainloop()