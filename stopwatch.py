from tkinter import *
from time import strftime

screen = Tk()
screen.title('Stop Watch')
screen.geometry('600x800')
screen.config(background='cyan')

hour = IntVar()
mins = IntVar()
sec = IntVar()

hour.set('00')
mins.set('00')
sec.set('00')

Label(screen, text = 'STOP WATCH', background= 'grey').pack(pady = 20)

Entry(screen,textvariable=hour, width=5, font=('Arial', 18)).pack()
Entry(screen,textvariable=mins, width=5, font=('Arial', 18)).pack()
Entry(screen, textvariable=sec, width=5, font=('Arial', 18)).pack()



def stop_watch():
    print(starting.cget('text'))
    # if(starting.cget('text')=='restart'):
    #     s = 0
    #     mins.set(0)
    #     hour.set(0)

    # if(starting.cget('text')== 'START'):
    #     starting.config(text = 'restart')
    
    # if (starting.)
    starting.config(state = 'disabled')
    s = sec.get()+1
    if s == 60:
        m = mins.set(mins.get()+1)
        s = 0
    if mins.get() == 60:
        hour.set(hour.get()+1)
        mins.set(0)
    sec.set(s)
    screen.after(100, stop_watch)



    # try:
    #     temp = 0      
    #     while temp >= 0:
    #         print(temp)
    #         m, s = divmod(temp, 60)
    #         if m > 60:
    #             h,m = divmod(m, 60)
    #         temp += 1
    #         mins.set(m)
    #         hours.set(h)
    #         sec.set(s)
    # except:print('error')

starting = Button(screen, text='START', font=('Arial', 15), command=stop_watch)
starting.pack(pady=20)

screen.mainloop()