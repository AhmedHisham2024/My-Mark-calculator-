import tkinter as tk
from tkinter import messagebox

def calculate_grade():
    try:
        # Get the values entered by the user
        mark = float(mark_entry.get())
        value_from = float(total_entry.get())

        if value_from == 0:
            messagebox.showerror("Error", "The total value cannot be zero!")
            return

        # Calculate the grade out of 20
        mark_twent = (mark * 20) / value_from

        # Display the result
        result_label.config(text=f"Your mark is {mark_twent:.2f} out of 20.", fg="green")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers!")

# Create the main application window
app = tk.Tk()
app.title("🎨 Grades Calculator")
app.geometry("350x300")
app.configure(bg="#f0f8ff")  # Light blue background

# Add a title label
title_label = tk.Label(app, text="Grades Calculator", font=("Helvetica", 16, "bold"), bg="#4682b4", fg="white")
title_label.pack(fill=tk.X, pady=10)

# Add a label and input field for the mark
mark_label = tk.Label(app, text="Enter your mark:", font=("Helvetica", 12), bg="#f0f8ff", fg="#333")
mark_label.pack(pady=5)
mark_entry = tk.Entry(app, font=("Helvetica", 12), bg="#fffacd", fg="#333", bd=2, relief="solid")
mark_entry.pack(pady=5)

# Add a label and input field for the total value
total_label = tk.Label(app, text="Enter the total possible mark:", font=("Helvetica", 12), bg="#f0f8ff", fg="#333")
total_label.pack(pady=5)
total_entry = tk.Entry(app, font=("Helvetica", 12), bg="#fffacd", fg="#333", bd=2, relief="solid")
total_entry.pack(pady=5)

# Add a button to calculate the grade
calculate_button = tk.Button(app, text="Calculate", font=("Helvetica", 12, "bold"), bg="#20b2aa", fg="white", bd=3, relief="raised", command=calculate_grade)
calculate_button.pack(pady=15)

# Add a label to display the result
result_label = tk.Label(app, text="", font=("Helvetica", 14, "bold"), bg="#f0f8ff")
result_label.pack(pady=10)

# Add a footer label
footer_label = tk.Label(app, text="Made with ❤️ by Your Grades Calculator", font=("Helvetica", 10), bg="#f0f8ff", fg="#555")
footer_label.pack(side=tk.BOTTOM, pady=10)

# Run the application
app.mainloop()
