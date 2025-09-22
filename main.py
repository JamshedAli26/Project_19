import tkinter as tk
from tkinter import messagebox

# Function to update expression in the entry box
def press(key):
    entry_var.set(entry_var.get() + str(key))

# Function to clear entry
def clear():
    entry_var.set("")

# Function to evaluate result
def equal():
    try:
        result = str(eval(entry_var.get()))
        entry_var.set(result)
    except:
        messagebox.showerror("Error", "Invalid Input")
        entry_var.set("")

# Main window
root = tk.Tk()
root.title("Digital Calculator")
root.geometry("350x480")
root.config(bg="#1e1e2f")

entry_var = tk.StringVar()

# Entry box
entry = tk.Entry(root, textvariable=entry_var, font=("Arial", 20, "bold"),
                 bg="#2a2a40", fg="white", bd=0, justify="right")
entry.pack(pady=20, padx=10, fill="both", ipady=15)

# Button style
btn_style = {
    "font": ("Arial", 16, "bold"),
    "bd": 0,
    "width": 5,
    "height": 2,
    "bg": "#2e2e4d",
    "fg": "white",
    "activebackground": "#ff9800",
    "activeforeground": "black"
}

# Frame for buttons
btn_frame = tk.Frame(root, bg="#1e1e2f")
btn_frame.pack()

# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

# Add buttons to frame
for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        if char == "=":
            btn = tk.Button(btn_frame, text=char, command=equal, **btn_style)
        else:
            btn = tk.Button(btn_frame, text=char, command=lambda ch=char: press(ch), **btn_style)
        btn.grid(row=r, column=c, padx=5, pady=5)

# Clear button
clear_btn = tk.Button(root, text="C", command=clear,
                      font=("Arial", 16, "bold"), bg="#e53935", fg="white",
                      activebackground="#ff5252", activeforeground="white",
                      bd=0, width=20, height=2)
clear_btn.pack(pady=10)

root.mainloop()
