import tkinter as tk
from tkinter import messagebox
import re

# Function to check password strength
def check_strength(event=None):
    pwd = password_entry.get()
    strength = ""
    color = "black"
    
    if len(pwd) == 0:
        strength = ""
    elif len(pwd) < 6:
        strength = "Weak"
        color = "red"
    elif re.search(r"[A-Za-z]", pwd) and re.search(r"\d", pwd) and len(pwd) >= 6:
        strength = "Medium"
        color = "orange"
    if re.search(r"[A-Z]", pwd) and re.search(r"[a-z]", pwd) and re.search(r"\d", pwd) and re.search(r"[!@#$%^&*(),.?\":{}|<>]", pwd) and len(pwd) >= 8:
        strength = "Strong"
        color = "green"
    
    strength_label.config(text=strength, fg=color)
    # Update window title
    if strength:
        root.title(f"Password Strength: {strength}")
    else:
        root.title("Password Strength Checker")

# Function to clear fields
def clear_fields():
    password_entry.delete(0, tk.END)
    strength_label.config(text="")
    root.title("Password Strength Checker")

# Function for submit button
def submit_password():
    pwd = password_entry.get()
    if not pwd:
        messagebox.showwarning("Warning", "Please enter a password!")
    else:
        messagebox.showinfo("Password Submitted", f"Your password strength is: {strength_label.cget('text')}")

# Main window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x200")
root.resizable(False, False)

# Top Frame for grouping
top_frame = tk.Frame(root, padx=20, pady=20)
top_frame.pack(fill="both", expand=True)

# Password Label and Entry
password_label = tk.Label(top_frame, text="Enter Password:")
password_label.grid(row=0, column=0, sticky="w")
password_entry = tk.Entry(top_frame, show="*", width=30)
password_entry.grid(row=0, column=1, padx=10, pady=10)
password_entry.bind("<KeyRelease>", check_strength)

# Strength Label
strength_label = tk.Label(top_frame, text="", font=("Arial", 12, "bold"))
strength_label.grid(row=1, column=1, sticky="w")

# Buttons
submit_btn = tk.Button(top_frame, text="Submit", width=12, command=submit_password)
submit_btn.grid(row=2, column=0, pady=20)

clear_btn = tk.Button(top_frame, text="Clear", width=12, command=clear_fields)
clear_btn.grid(row=2, column=1, pady=20, sticky="w")

# Run the application
root.mainloop()
