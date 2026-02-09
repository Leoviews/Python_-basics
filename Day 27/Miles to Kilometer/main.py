from tkinter import*

def miles_to_km():
    miles = float(miles_input.get())
    km = miles * 1.609
    kilometer_result_label.config(text=str(km),font=("Arial",24,"normal"))

window =Tk()
window.title("Miles to Km Convertor")
window.config(padx=20,pady=20)

miles_input = Entry(width=7,font=("Arial",24,"normal"))
miles_input.grid(column=1,row=0)

miles_label = Label(text="Miles",font=("Arial",24,"normal"))
miles_label.grid(column=2,row=0)

is_equal_label = Label(text="is equal to",font=("Arial",24,"normal"))
is_equal_label.grid(column=0,row=1)

kilometer_result_label = Label(text="0",font=("Arial",24,"normal"))
kilometer_result_label.grid(column=1,row=1)

kilometer_label = Label(text='Km',font=("Arial",24,"normal"))
kilometer_label.grid(column=2,row=1)

calculate_button = Button(text="Calculate",command=miles_to_km)
calculate_button.grid(column=1,row=2)



window.mainloop()