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
    # if len(pw)<8:
    #     print('Password needs to have at least 8 digits.')
    # for s in symbols:
    #     if s in pw:
            
    pass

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
    def __init__(self, id_post, title_sketch, tags, story, posted_date):
        self.id_post = id_post
        self.title_sketch = title_sketch
        self.story = story
        self.posted_date = posted_date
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
        signin = tk.Frame(App, bg='#bed2d7')
        signin_lbl = tk.Label(signin, text='Sign in', anchor='news', pady=20, font=('Arial', 20))
        signin_lbl.grid(row=0, column=0, columnspan=2)
        # email entry
        em_lbl = tk.Label(signin, text='Email: ', pady=10, font=('Arial', 14), padx=1)
        em_lbl.grid(row=1, column=0)
        em_entry = tk.Entry(signin, font=('Arial', 12))
        em_entry.grid(row=2, column=0)
        # username entry
        un_lbl = tk.Label(signin, text='Username: ', pady=10, font=('Arial', 14), padx=1)
        un_lbl.grid(row=3, column=0)
        un_entry = tk.Entry(signin, font=('Arial', 12))
        un_entry.grid(row=4, column=0)
        # password entry
        pw_lbl = tk.Label(signin, text='Password: ', pady=10, font=('Arial', 14), padx=1)
        pw_lbl.grid(row=5, column=0)
        pw_entry = tk.Entry(signin, font=('Arial', 12), show='°')
        pw_entry.grid(row=6, column=0)
        signin_btn = tk.Button(signin, text='Login', command=validate_newAccount(em=em_entry.get(), un=un_entry.get(), pw=pw_entry.get()))
        signin_btn.grid(row=7, column=0)

    def Login():
        login = tk.Frame(App, bg='#bed2d7')
        login_lbl = tk.Label(login, text='Log in', pady=20, font=('Arial', 20))
        login_lbl.grid(row=0, column=0, columnspan=2)
        # username entry
        un_lbl = tk.Label(login, text='Username: ', pady=10, font=('Arial', 14), padx=1)
        un_lbl.grid(row=1, column=0)
        un_entry = tk.Entry(login, font=('Arial', 12))
        un_entry.grid(row=2, column=0)
        # password entry
        pw_lbl = tk.Label(login, text='Password: ', pady=10, font=('Arial', 14), padx=1)
        pw_lbl.grid(row=3, column=0)
        pw_entry = tk.Entry(login, font=('Arial', 12), show='°')
        pw_entry.grid(row=4, column=0)
        login_btn = tk.Button(login, text='Login', command=validate_login())
        login_btn.grid(row=5, column=0)

Dreamlink = App(root)

Dreamlink.mainloop()