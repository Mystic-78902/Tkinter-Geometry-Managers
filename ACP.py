import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:

        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        dob = date(year, month, day)
        today = date.today()
        
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
              
        messagebox.showinfo("Age Calculator", f"Your age is: {age} years")
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers for day, month, and year.")

root = tk.Tk()
root.title("Age Calculator")

tk.Label(root, text="Enter your Date of Birth").grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(root, text="Day:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
tk.Label(root, text="Month:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
tk.Label(root, text="Year:").grid(row=3, column=0, padx=5, pady=5, sticky="e")

day_entry = tk.Entry(root)
month_entry = tk.Entry(root)
year_entry = tk.Entry(root)

day_entry.grid(row=1, column=1, padx=5, pady=5)
month_entry.grid(row=2, column=1, padx=5, pady=5)
year_entry.grid(row=3, column=1, padx=5, pady=5)

tk.Button(root, text="Calculate Age", command=calculate_age).grid(row=4, column=0, columnspan=2, pady=10)

root.mainloop()
