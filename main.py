from tkinter import *

def show_text():
    label.config(text=entry.get())

window = Tk()
window.title("Entry, Button, Label")
window.geometry("300x150")
window.config(bg="lightyellow")

entry = Entry(window)
entry.pack(pady=10)

button = Button(window, text="Show Text", command=show_text)
button.pack()

label = Label(window, text="", bg="lightyellow")
label.pack(pady=10)

window.mainloop()