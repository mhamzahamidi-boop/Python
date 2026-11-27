import tkinter as tk
from tkinter import ttk

win = tk.Tk()
win.title('Label Frame')

label_frame = ttk.LabelFrame(win, text='Enter your details below', padding=10)
label_frame.grid(row=0, column=0, padx=15, pady=15, sticky='nsew')

fields = [
    'What is your name :',
    'What is your age',
    'What is your gender :',
    'Country :',
    'State :',
    'City :',
    'address'
]

entries = {}

for idx, text in enumerate(fields):
    lbl = ttk.Label(label_frame, text=text)
    lbl.grid(row=idx, column=0, padx=5, pady=4, sticky='w')

    ent = ttk.Entry(label_frame, width=22)
    ent.grid(row=idx, column=1, padx=5, pady=4, sticky='w')
    entries[text] = ent


def on_submit():
    for label_text, ent_widget in entries.items():
        print(f"{label_text} {ent_widget.get()}")
    print("-" * 30)


submit_btn = ttk.Button(label_frame, text='Submit', command=on_submit)
submit_btn.grid(row=len(fields), column=0, columnspan=2, pady=(8, 0))

win.mainloop()