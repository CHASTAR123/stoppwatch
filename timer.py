from tkinter import *

screen = Tk()
screen.title('Timer')
screen.geometry('600x400')
screen.config(background='cyan')

hour = StringVar()
mins = StringVar()
sec = StringVar()

hour.set('00')
mins.set('00')
sec.set('00')

Label(screen, text='TIMER', bg='grey', font=('Arial', 20)).pack(pady=20)

Entry(screen,timer=hour, width=5, font=('Arial', 18)).pack()
Entry(screen,timer=mins, width=5, font=('Arial', 18)).pack()
Entry(screen, timer=sec, width=5, font=('Arial', 18)).pack()

def start_timer():
    pass



Button(screen, text='START', font=('Arial', 15), command=start_timer).pack(pady=20)

screen.mainloop()
