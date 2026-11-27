[tkinterproject.py](https://github.com/user-attachments/files/35508512/tkinterproject.py)
# Python
# Python Tkinter Tutorial

import tkinter as tk
from tkinter import ttk
from csv import DictWriter
import os

# Create Window
win = tk.Tk()
win.title("GUI")
win.geometry("450x350")

# Create Labels

name_label = ttk.Label(win, text="Enter your name:")
name_label.grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)

email_label = ttk.Label(win, text="Enter your email:")
email_label.grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)

age_label = ttk.Label(win, text="Enter your age:")
age_label.grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)

gender_label = ttk.Label(win, text="Select your gender:")
gender_label.grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)


# Create Entry Boxes

name_var = tk.StringVar()
name_entrybox = ttk.Entry(win, width=20, textvariable=name_var)
name_entrybox.grid(row=0, column=1, padx=5, pady=5)

email_var = tk.StringVar()
email_entrybox = ttk.Entry(win, width=20, textvariable=email_var)
email_entrybox.grid(row=1, column=1, padx=5, pady=5)

age_var = tk.StringVar()
age_entrybox = ttk.Entry(win, width=20, textvariable=age_var)
age_entrybox.grid(row=2, column=1, padx=5, pady=5)


# Create Combobox

gender_var = tk.StringVar()

gender_combobox = ttk.Combobox(
    win,
    width=18,
    textvariable=gender_var,
    state="readonly"
)

gender_combobox["values"] = ("Male", "Female", "Other")
gender_combobox.current(0)
gender_combobox.grid(row=3, column=1, padx=5, pady=5)


# Create Radio Buttons

usertype = tk.StringVar()

radiobtn1 = ttk.Radiobutton(
    win, text="Student", value="Student", variable=usertype
)
radiobtn1.grid(row=4, column=0, padx=5, pady=5)

radiobtn2 = ttk.Radiobutton(
    win, text="Teacher", value="Teacher", variable=usertype
)
radiobtn2.grid(row=4, column=1, padx=5, pady=5)


# Create Checkbutton

checkbtn_var = tk.IntVar()

checkbtn = ttk.Checkbutton(
    win,
    text="Subscribe to newsletter",
    variable=checkbtn_var
)

checkbtn.grid(row=5, column=0, columnspan=2, pady=5)


# Action Function

def action():

    username = name_var.get()
    userage = age_var.get()
    user_email = email_var.get()

    user_gender = gender_var.get()
    user_type = usertype.get()

    if checkbtn_var.get() == 0:
        subscribed = "No"
    else:
        subscribed = "Yes"

    # Write to CSV File

    field_names = [
        "UserName",
        "User Email Address",
        "User Age",
        "User Gender",
        "User Type",
        "Subscribed"
    ]

    file_exists = os.path.isfile("file.csv")

    with open("file.csv", "a", newline="") as f:

        dict_writer = DictWriter(
            f,
            fieldnames=field_names
        )

        if not file_exists or os.path.getsize("file.csv") == 0:
            dict_writer.writeheader()

        dict_writer.writerow({
            "UserName": username,
            "User Email Address": user_email,
            "User Age": userage,
            "User Gender": user_gender,
            "User Type": user_type,
            "Subscribed": subscribed
        })

    # Print User Information

    print(f"{username} is {userage} years old, {user_email}")
    print(user_gender, user_type, subscribed)

    # Save Data in TXT File

    with open("file.txt", "a") as f:
        f.write(
            f"{username},{userage},{user_email},"
            f"{user_gender},{user_type},{subscribed}\n"
        )

    # Clear Entry Boxes

    name_entrybox.delete(0, tk.END)
    email_entrybox.delete(0, tk.END)
    age_entrybox.delete(0, tk.END)

    # Change Colors

    name_label.configure(foreground="#b388ff")
    submit_button.configure(foreground="blue")


# Create Submit Button

submit_button = tk.Button(
    win,
    text="Submit",
    command=action
)

submit_button.grid(row=6, column=0, columnspan=2, pady=10)


# Run Window

win.mainloop()
