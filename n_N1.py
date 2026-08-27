# from tkinter import *
import tkinter as tk
from tkinter import filedialog as fd, filedialog
from tkinter import messagebox as mb
import os

# import random
from tkinter.messagebox import showerror
# from pip._internal.operations import check

current_path=''

def choose_directory():
    global current_path
    current_path= path
    e.delete(0,'end')
    folder = filedialog.askdirectory()
    e.delete(0,tk.END)
    # e.insert(0,folder)
    e.insert(tk.END,folder)
    open_directory(folder)


def open_directory(path):
    try:
        items= sorted(os.listdir(path))
        for item in items:
            full_path = os.path.join(path,item)
            if os.path.isdir(full_path):
                listbox.insert(tk.END,f"📁 {item}")
            else:
                listbox.insert(tk.END,f"📋 {item}")
    except Exception as err:
        mb.showerror('Показывать ошибку',err)
    print(items)

def open_selected(event):
    selection = listbox.curselection()
    print(selection)
    name=listbox.get(selection[0])
    name= name[2:]
    full_path = os.path.join(current_path,name)

    if os.path.isdir(full_path):
       open_directory(full_path)
 def go_back():

win = tk.Tk()
win.geometry('700x500')
win.title('Мини-проводник')

e = tk.Entry(win,width=80)
e.pack(pady=10)
b = tk.Button(win,text="Выбрать папку",command=choose_directory )
b.pack(pady=10)

listbox=tk.Listbox(win,height=20,width=80,font='arial 10 ')
listbox.pack(pady=10)

listbox.bind("<Double-Button-1>", open_selected)


win.mainloop()