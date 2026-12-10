#place
import tkinter as tk
root = tk.Tk()
root.geometry("350x250")
label1 = tk.Label(root, text="Welcome")
label1.place(x=50, y=50)
button1 = tk.Button(root, text="Click Me")
button1.place(x=50, y=100)
root.mainloop()