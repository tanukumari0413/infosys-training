from tkinter import *

root = Tk()
root.title("Frame Example")
root.geometry("500x400")

# Create Frame
frame = Frame(root, bg="lightblue", width=400, height=300)
frame.pack(pady=20)

# Add widgets inside Frame
Label(frame, text="Registration Form", font=("Arial", 18)).pack(pady=10)

Button(frame, text="Submit").pack(pady=10)

root.mainloop()