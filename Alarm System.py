import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import threading
import time
import winsound

#  Window

root = tk.Tk()
root.title("Alarm Clock")
root.geometry("400x300")
root.resizable(False, False)

#  Title

title = tk.Label(
    root,
    text="Alarm Clock",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

# Current Time

time_label = tk.Label(
    root,
    font=("Arial", 18),
    fg="blue"
)
time_label.pack()


def update_time():
    current_time = datetime.now().strftime("%I:%M:%S %p")
    time_label.config(text=current_time)
    root.after(1000, update_time)


#  Alarm Input

instruction = tk.Label(
    root,
    text="Enter Alarm Time (HH:MM:SS AM/PM)",
    font=("Arial", 11)
)
instruction.pack(pady=10)

alarm_entry = tk.Entry(
    root,
    font=("Arial", 16),
    justify="center"
)
alarm_entry.pack()


# Alarm Function

def alarm():

    while True:

        current_time = datetime.now().strftime("%I:%M:%S %p")
        alarm_time = alarm_entry.get().strip()

        if current_time == alarm_time:

            for i in range(20):
                winsound.Beep(1000, 500)

            messagebox.showinfo("Alarm", "Time's Up!")

            break

        time.sleep(1)


# Set Alarm

def set_alarm():

    thread = threading.Thread(target=alarm)
    thread.daemon = True
    thread.start()

    messagebox.showinfo(
        "Alarm",
        "Alarm Set Successfully!"
    )


set_button = tk.Button(
    root,
    text="Set Alarm",
    font=("Arial", 14),
    command=set_alarm
)

set_button.pack(pady=20)

#  Start

update_time()

root.mainloop()