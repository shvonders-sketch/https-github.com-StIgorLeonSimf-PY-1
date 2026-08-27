"""Просмотр
изображений"""
import tkinter as tk
# from tkinter import *
from PIL import Image, ImageTk
from tkinter import filedialog as fd
from tkinter import messagebox as mb



def open_file():
   try:
    file = fd.askopenfilename()
    img = Image.open(file)
    imgconv = img
    win_width = 500
    win_height = 500
    img.thumbnail((win_width, win_height))
    imgtk = ImageTk.PhotoImage(img)
    l.configure(image=imgtk)
    l.image= imgtk




win = tk.Tk()
win.title("PHOTO")
win.geometry("600x500")
mainmenu = tk.Menu(win)
win.config(menu=mainmenu)

filemenu = tk.Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Открыть...", command=open_file)
filemenu.add_separator()
filemenu.add_command(label="Выход", command=quit)
mainmenu.add_cascade(label="Файл", menu=filemenu)
l = tk.Label(win)
l.pack(pady=10)

win.mainloop()


