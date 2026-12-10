
import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("Student Registration Form")
root.geometry("650x650")
root.resizable(False, False)

# Store student records
students = []

# Heading
title = tk.Label(
    root,
    text="STUDENT REGISTRATION FORM",
    font=("Arial", 20, "bold"),
    fg="blue"
)
title.pack(pady=15)

# Main Frame
frame = tk.LabelFrame(root, text="Student Details", padx=20, pady=15)
frame.pack(padx=20, pady=10, fill="both")

# Variables
name_var = tk.StringVar()
age_var = tk.StringVar()
gender_var = tk.StringVar(value="Male")
course_var = tk.StringVar(value="Select Course")
city_var = tk.StringVar()
terms_var = tk.IntVar()

# Name
tk.Label(frame, text="Full Name:").grid(row=0, column=0, sticky="w", pady=8)
name_entry = tk.Entry(frame, textvariable=name_var, width=35)
name_entry.grid(row=0, column=1, pady=8)

# Age
tk.Label(frame, text="Age:").grid(row=1, column=0, sticky="w", pady=8)
age_entry = tk.Entry(frame, textvariable=age_var, width=35)
age_entry.grid(row=1, column=1, pady=8)

# Gender - Radio Buttons
tk.Label(frame, text="Gender:").grid(row=2, column=0, sticky="w", pady=8)

gender_frame = tk.Frame(frame)
gender_frame.grid(row=2, column=1, sticky="w")

tk.Radiobutton(
    gender_frame, text="Male",
    variable=gender_var, value="Male"
).pack(side="left")

tk.Radiobutton(
    gender_frame, text="Female",
    variable=gender_var, value="Female"
).pack(side="left")

tk.Radiobutton(
    gender_frame, text="Other",
    variable=gender_var, value="Other"
).pack(side="left")

# Course - Dropdown
tk.Label(frame, text="Course:").grid(row=3, column=0, sticky="w", pady=8)

courses = ["B.Tech", "BCA", "MCA", "MBA", "BBA"]

course_dropdown = tk.OptionMenu(frame, course_var, *courses)
course_dropdown.config(width=30)
course_dropdown.grid(row=3, column=1, pady=8)

# City
tk.Label(frame, text="City:").grid(row=4, column=0, sticky="w", pady=8)

cities = ["Jaipur", "Delhi", "Mumbai", "Bangalore", "Other"]
city_dropdown = tk.OptionMenu(frame, city_var, *cities)
city_dropdown.grid(row=4, column=1, pady=8, sticky="w")

# Terms and Conditions
tk.Checkbutton(
    frame,
    text="I agree to the terms and conditions",
    variable=terms_var
).grid(row=5, column=0, columnspan=2, pady=15)


# Submit Function
def submit_form():

    name = name_var.get().strip()
    age = age_var.get().strip()
    gender = gender_var.get()
    course = course_var.get()
    city = city_var.get()

    if not name or not age:
        messagebox.showerror("Error", "Please fill all fields")
        return

    if not age.isdigit() or int(age) <= 0:
        messagebox.showerror("Error", "Enter a valid age")
        return

    if course == "Select Course" or not city:
        messagebox.showerror("Error", "Select course and city")
        return

    if not terms_var.get():
        messagebox.showwarning("Warning", "Accept terms and conditions")
        return

    student = {
        "Name": name,
        "Age": age,
        "Gender": gender,
        "Course": course,
        "City": city
    }

    students.append(student)

    messagebox.showinfo("Success", "Registration Successful!")

    reset_form()


# Reset Function
def reset_form():

    name_var.set("")
    age_var.set("")
    gender_var.set("Male")
    course_var.set("Select Course")
    city_var.set("")
    terms_var.set(0)


# Separate Window - View Records
def view_records():

    window = tk.Toplevel(root)
    window.title("Registered Students")
    window.geometry("550x400")

    tk.Label(
        window,
        text="REGISTERED STUDENTS",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    if not students:
        tk.Label(
            window,
            text="No student records found!"
        ).pack(pady=20)
        return

    for index, student in enumerate(students, start=1):

        details = (
            f"{index}. {student['Name']} | "
            f"Age: {student['Age']} | "
            f"Gender: {student['Gender']} | "
            f"Course: {student['Course']} | "
            f"City: {student['City']}"
        )

        tk.Label(
            window,
            text=details,
            font=("Arial", 10),
            wraplength=500,
            justify="left"
        ).pack(anchor="w", padx=15, pady=5)


# Buttons Frame
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

# Submit Button
tk.Button(
    button_frame,
    text="SUBMIT",
    width=12,
    bg="green",
    fg="white",
    command=submit_form
).grid(row=0, column=0, padx=5)

# Reset Button
tk.Button(
    button_frame,
    text="RESET",
    width=12,
    bg="orange",
    command=reset_form
).grid(row=0, column=1, padx=5)

# View Records Button
tk.Button(
    button_frame,
    text="VIEW RECORDS",
    width=15,
    bg="blue",
    fg="white",
    command=view_records
).grid(row=0, column=2, padx=5)

# Exit Button
tk.Button(
    root,
    text="EXIT",
    width=12,
    bg="red",
    fg="white",
    command=root.destroy
).pack(pady=5)

# Main Loop
root.mainloop()
