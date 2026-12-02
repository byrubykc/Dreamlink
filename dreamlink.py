# Dreamlink mobile app
import tkinter as tk
# creation and modification of the main window (or first, idk)
root = tk.Tk()
root.title('Dreamlink')
root.geometry('393x873')#resolution size of my phone

# im learning tkinter wait
# the color is just to know where the frame is
frm = tk.Frame(root, relief='solid', borderwidth=1, width=393, height=100, bg='#ff99cc')
frm.grid()
root.configure()
tk.Label(frm, text='Hello WOrld').grid(column=0, row=0)
tk.Button(frm, relief='ridge', borderwidth=1, text="X", cursor='hand2', command=frm.grid_remove).grid(column=10, row=200, sticky=tk.N+tk.E+tk.S+tk.W)
frm.grid_propagate(0)
# functions

# classes

# main class

root.mainloop()