import random
from tkinter import *
import pandas as pd
BACKGROUND_COLOR = "#B1DDC6"
word_choice=None

#word file reading
try:
    words_df=pd.read_csv("data/to_learn")
except FileNotFoundError:
    words_df=pd.read_csv("data/german_words.csv")
finally:
    words_dict=words_df.to_dict(orient="records")

#for when the checkmark is clicked
def update_words():
    global word_choice
    words_dict.remove(word_choice)
    to_learn_df=pd.DataFrame(words_dict)
    to_learn_df.to_csv("data/to_learn", index=False)

    next_card()


    

#for going to another random card
def next_card():
    global word_choice, flip_timer
    window.after_cancel(flip_timer)
    word_choice=random.choice(words_dict)
    new_word=word_choice["German"]
    card.itemconfig(card_image, image=front_img)
    card.itemconfig(word, text=new_word, fill="black")
    card.itemconfig(title,text="German",fill="black")
    flip_timer=window.after(3000, display_back)

#for showing the back of the card
def display_back():
    card.itemconfig(card_image,image=back_img)
    card.itemconfig(word,text=word_choice["English"],fill="white")
    card.itemconfig(title,text="English",fill="white")

#UI Setup
window=Tk()
window.title("FLash Cards")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)

flip_timer=window.after(3000, display_back)

card=Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
front_img=PhotoImage(file="images/card_front.png")
back_img=PhotoImage(file="images/card_back.png")
card_image=card.create_image(400, 263, image=front_img)
word=card.create_text(400, 263, text="word", font=("Ariel", 60, "bold"))
title=card.create_text(400, 150, text="German", font=("Ariel", 40, "italic"))
card.grid(columnspan=2, column=0, row=0)

wrong_img=PhotoImage(file="images/wrong.png")
wrong_button=Button(image=wrong_img,highlightthickness=0, bd=0, command=next_card)
wrong_button.grid(column=0,row=1)

right_img=PhotoImage(file="images/right.png")
right_button=Button(image=right_img,highlightthickness=0,bd=0, command=update_words)
right_button.grid(column=1,row=1)

next_card()

window.mainloop()