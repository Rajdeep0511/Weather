from tkinter import *
from tkinter import ttk
import requests

win = Tk()
win.title("PALTECH")
win.config(bg="purple")
win.geometry("500x550+500+200")  # FIX 1: increased height to show all labels

city_name = StringVar()
api_key = "97ebaa04a04f4f812990aebcbedd0635"

def get():
    city = city_name.get()
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        data = requests.get(url).json()

        weather = data['weather'][0]['main']
        description = data['weather'][0]['description']
        temp = data['main']['temp']
        pressure = data['main']['pressure']

        w_label1.config(text=weather)
        wd_label1.config(text=description)
        temp_label1.config(text=str(temp) + " °C")
        pre_label1.config(text=str(pressure) + " hPa")

    except Exception as e:
        w_label1.config(text="Error")
        wd_label1.config(text="Invalid City")
        temp_label1.config(text="-")
        pre_label1.config(text="-")

def on_type(event):
    typed = city_name.get()
    if typed == "":
        com['values'] = list_cities  # show all if empty
    else:
        filtered = [c for c in list_cities if typed.lower() in c.lower()]
        com['values'] = filtered

    # Auto-open the dropdown when typing
    if com['values']:
        com.event_generate('<Down>') 

name_label = Label(win, text="PALTECH Weather App", font=("ALGERIAN", 25, "bold"), bg="purple", fg="white")
name_label.place(x=25, y=10, height=60, width=450)

list_cities = [
    'Ahmedabad', 'Bengaluru', 'Bhopal', 'Bhubaneswar', 'Chandigarh',
    'Chennai', 'Delhi', 'Guwahati', 'Hyderabad', 'Jaipur',
    'Jammu', 'Kochi', 'Kolkata', 'Lucknow', 'Mumbai',
    'Nagpur', 'Patna', 'Pune', 'Ranchi', 'Srinagar',
    'Surat', 'Thiruvananthapuram', 'Visakhapatnam'
] 


com = ttk.Combobox(win, values=list_cities, font=("Agency FB", 20, "bold"), textvariable=city_name)
com.place(x=25, y=90, height=50, width=450)
com.bind("<KeyRelease>", on_type)

done_button = Button(win, text="DONE", font=("Times New Roman", 25, "bold"), command=get)  # FIX 2: added command=get
done_button.place(x=200, y=160, height=50, width=100)

w_label = Label(win, text="Weather Climate", font=("Times New Roman", 20), bg="purple", fg="white")
w_label.place(x=25, y=230, height=50, width=220)
w_label1 = Label(win, text="", font=("Times New Roman", 20), bg="purple", fg="white")
w_label1.place(x=260, y=230, height=50, width=220)

wd_label = Label(win, text="Description", font=("Times New Roman", 20), bg="purple", fg="white")
wd_label.place(x=25, y=300, height=50, width=220)
wd_label1 = Label(win, text="", font=("Times New Roman", 20), bg="purple", fg="white")
wd_label1.place(x=260, y=300, height=50, width=220)

temp_label = Label(win, text="Temperature", font=("Times New Roman", 20), bg="purple", fg="white")
temp_label.place(x=25, y=370, height=50, width=220)
temp_label1 = Label(win, text="", font=("Times New Roman", 20), bg="purple", fg="white")
temp_label1.place(x=260, y=370, height=50, width=220)

pre_label = Label(win, text="Pressure", font=("Times New Roman", 20), bg="purple", fg="white")
pre_label.place(x=25, y=440, height=50, width=220)
pre_label1 = Label(win, text="", font=("Times New Roman", 20), bg="purple", fg="white")  # FIX 3: changed default text from "Pressure" to ""
pre_label1.place(x=260, y=440, height=50, width=220)

win.mainloop()