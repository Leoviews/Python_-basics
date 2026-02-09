from tkinter import*
import pandas as pd
import random


BACKGROUND_COLOR = "#B1DDC6"


current_card={}
to_learn={}

# # data = pd.read_csv('./data/french_words.csv')
# to_learn= data.to_dict(orient="records")
try:
    data= pd.read_csv('./data/words_to_learn.csv')
except FileNotFoundError:
    original_data =pd.read_csv("data/french_words.csv")
    to_learn= original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")

def is_known():
    to_learn.remove(current_card)
    print(len(to_learn))
    df=pd.DataFrame(to_learn)
    df.to_csv("data/words_to_learn.csv",index=False)
    next_card()


def next_card():
    global current_card,flip_timer
    window.after_cancel(flip_timer) # this stops timer when we are choosing a card before 3 sec
    current_card= random.choice(to_learn)
    canvas.itemconfig(card_title,text="French",fill="black")
    canvas.itemconfig(card_word,text=current_card["French"],fill="black")
    canvas.itemconfig(background_image,image=front_img)
    flip_timer=window.after(3000, flip_card) #continues the timing and to keep track to cancel

def flip_card():
    canvas.itemconfig(background_image,image=back_img)
    canvas.itemconfig(card_title,text="English",fill="white")
    canvas.itemconfig(card_word,text=current_card["English"],fill="white")


#-------------------------------------------------UI-----------------------------------#
window=Tk()
window.title("Flashy")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)
# window.configure(bg=BACKGROUND_COLOR)
flip_timer=window.after(3000,flip_card)
#Canvas
canvas=Canvas(width=800,height=526,)
front_img =PhotoImage(file="./images/card_front.png")
back_img = PhotoImage(file="./images/card_back.png")
background_image=canvas.create_image(400,263,image=front_img)
card_title= canvas.create_text(400,150,text="",font=("Ariel",40,"italic"))
card_word=canvas.create_text(400,263,text="",font=("Ariel",60,"bold"))
canvas.grid(column=0,row=0,columnspan=2) # columnspan =2 helps to achieve 2 columns so we can add cross and right button
canvas.configure(bg=BACKGROUND_COLOR,highlightthickness=0)



#buttons
cross=PhotoImage(file="./images/wrong.png")
cross_button = Button(image=cross,command=next_card,highlightthickness=0)
cross_button.grid(column=0,row=1)

right=PhotoImage(file="./images/right.png")
right_button = Button(image=right,command=is_known,highlightthickness=0)
right_button.grid(column=1,row=1)


next_card()




window.mainloop()
