#create widgets using loop:

import tkinter as tk
from tkinter import ttk

win = tk.Tk()
win.title('LOOP')

labels = [
    'What is your name : ',
    'What is your age : ',
    'What is your gender : ',
    'Country : ',
    'State : ',
    'City : ',
    'Address : '
]

for i in range(len(labels)):
    cur_label = ttk.Label(win, text=labels[i])
    cur_label.grid(row=i, column=0, sticky=tk.W, padx=4, pady=4)

# Entry boxes ke liye StringVars
user_info = {
    'name': tk.StringVar(),
    'age': tk.StringVar(),
    'gender': tk.StringVar(),
    'country': tk.StringVar(),
    'state': tk.StringVar(),
    'city': tk.StringVar(),
    'address': tk.StringVar(),
}

counter = 0
for key in user_info:
    cur_entrybox = ttk.Entry(win, width=22, textvariable=user_info[key])
    cur_entrybox.grid(column=1, row=counter, padx=10, pady=4)
    counter += 1


def submit():
    for key, var in user_info.items():
        print(f"{key.capitalize()}: {var.get()}")
    print("-" * 25)


submit_btn = ttk.Button(win, text='Submit', command=submit)
submit_btn.grid(row=len(labels), column=0, columnspan=2, pady=10)

win.mainloop()