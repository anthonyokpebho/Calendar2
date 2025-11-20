from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from tkinter import filedialog
import calendar

scr=Tk()
scr.geometry("600x600")
scr.config(background="Red",bd=10,borderwidth=10,relief="ridge")

def output():
    Info=int(Date.get())
    print(Date.get())
    print(calendar.calendar(Info))
    Content=(calendar.calendar(Info))
    Label(scr,text=Content).grid(padx=25)
    scr.mainloop()

Label(scr,text="Calendar",background="orange",border=3,borderwidth=5,relief="sunken").pack(side="top",pady=15)
Label(scr,text="Type in the affirmed Date",background="orange",border=3,borderwidth=5,relief="raised").pack(side="top",pady=20)
Date=Entry(scr,background="red")
Date.pack(side="top",pady=23)
Button(scr,text="Display Calendar",command=output).pack(pady=20)

scr.mainloop()