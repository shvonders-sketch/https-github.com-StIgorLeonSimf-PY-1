"""Просмотр
изображений"""

from tkinter import *
from PIL import Image, ImageTk
from tkinter import filedialog as fd

def open():


window = Tk()
window.title("PHOTO")
window.geometry("500x500")
mainmenu = Menu(window)
window.config(menu=mainmenu)

filemenu = Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Открыть...", command=open)
filemenu.add_separator()
filemenu.add_command(label="Выход", command=quit)
mainmenu.add_cascade(label="Файл", menu=filemenu)

window.mainloop()


