from tkinter import*

window = Tk()
window.title("My first GUI program")
window.minsize(width=500,height=300)
window.config(padx=100,pady=200)

#Label
my_label = Label(text ="I am a Label",font=("Arial",24,"bold"))
my_label.grid(column=0,row=0) # to show on a screen
my_label.config(padx=50,pady=50)

#to change the particular properties of label
my_label["text"] ="New Text"
my_label.config(text= "New Text")

#Button

def button_clicked():
    print("I got clicked")
    note = input.get()
    my_label.config(text = note)

button = Button(text = "click me", command=button_clicked)
button.grid(column=1,row=1)

button2=Button(text="button_click",command=button_clicked)
button2.grid(column=2,row=0)

#Entry
input =Entry(width=10)
input.grid(column=3,row=3)





window.mainloop() #while:
                        #true


