
import tkinter as tk
from tkinter import messagebox

# 1. Temperature conversion function
def convert():
    try:
        temp = float(entry_temp.get())
        choice = conversion.get()

        if choice == "Celsius to Fahrenheit":
            result = (temp * 9/5) + 32
            label_result.config(text=f"Result: {result:.2f} °F")

        elif choice == "Fahrenheit to Celsius":
            result = (temp - 32) * 5/9
            label_result.config(text=f"Result: {result:.2f} °C")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid temperature!")


# 2. Designing the GUI
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("400x350")
root.config(bg="lightblue")

# Heading
heading = tk.Label(
    root,
    text="Temperature Converter",
    font=("Arial", 20, "bold"),
    bg="lightblue"
)
heading.pack(pady=20)

# Temperature input
label_temp = tk.Label(
    root,
    text="Enter Temperature:",
    font=("Arial", 12),
    bg="lightblue"
)
label_temp.pack()

entry_temp = tk.Entry(root, font=("Arial", 14))
entry_temp.pack(pady=10)

# Conversion options
conversion = tk.StringVar()
conversion.set("Celsius to Fahrenheit")

option = tk.OptionMenu(
    root,
    conversion,
    "Celsius to Fahrenheit",
    "Fahrenheit to Celsius"
)
option.pack(pady=10)

# Convert button
btn = tk.Button(
    root,
    text="Convert",
    font=("Arial", 12, "bold"),
    command=convert,
    bg="green",
    fg="white"
)
btn.pack(pady=15)

# Result label
label_result = tk.Label(
    root,
    text="Result: ",
    font=("Arial", 16, "bold"),
    bg="lightblue"
)
label_result.pack(pady=10)

# 3. Run the GUI
root.mainloop()
