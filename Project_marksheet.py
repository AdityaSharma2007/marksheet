import tkinter as tk
from tkinter import messagebox
import pandas as pd
import random
import os

# Define the school name as a variable
SCHOOL_NAME = "43078-D A V PUBLIC SCHOOL GHUMARWIN BILASPUR H.P."

# Function to generate random marks
def generate_random_marks():
    return {
        'Mathematics': random.randint(55, 100),
        'Science': random.randint(59, 100),
        'English': random.randint(80, 100),
        'Social Science': random.randint(70, 100),
        'Hindi': random.randint(80, 100)
    }

# Function to calculate total and percentage
def calculate_results(marks):
    total = sum(marks.values())
    percent = (total / 500) * 100
    return total, percent

# Convert marks to alphabet grades
def convert_marks_to_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    elif marks >= 50:
        return 'E'
    else:
        return 'F'

# Save to Excel
def save_to_excel(name, dob, marks, total, percent):
    data = {
        'Name': [name],
        'Date of Birth': [dob],
        'Mathematics': [marks['Mathematics']],
        'Science': [marks['Science']],
        'English': [marks['English']],
        'Social Science': [marks['Social Science']],
        'Hindi': [marks['Hindi']],
        'Total Marks': [total],
        'Percentage': [percent]
    }
    df = pd.DataFrame(data)
    file = 'marksheets.xlsx'
    if os.path.exists(file):
        existing_df = pd.read_excel(file)
        df = pd.concat([existing_df, df], ignore_index=True)
    df.to_excel(file, index=False)

# Retrieve existing data
def retrieve_from_excel(name):
    file = 'marksheets.xlsx'
    if os.path.exists(file):
        df = pd.read_excel(file)
        if 'Name' in df.columns:
            result = df[df['Name'] == name]
            if not result.empty:
                return result.iloc[-1]
    return None

# Generate certificate window
def show_certificate(name, dob, marks, total, percent):
    cert_win = tk.Toplevel(root)
    cert_win.title("Marksheet Certificate")
    cert_win.geometry("827x1169")
    canvas = tk.Canvas(cert_win, width=827, height=1169, bg='#f3e6ff')
    canvas.pack()

    # Purple border
    canvas.create_rectangle(5, 5, 822, 1164, outline='purple', width=5)

    # Title Box with purple border
    canvas.create_rectangle(50, 10, 777, 150, outline='purple', width=3)
    canvas.create_text(410, 30, text="CENTRAL BOARD OF SECONDARY EDUCATION", font=("Arial", 18, "bold"), fill='purple')
    canvas.create_text(410, 60, text="MARKS STATEMENT CUM CERTIFICATE", font=("Arial", 16, "bold"), fill='purple')
    canvas.create_text(410, 90, text="SECONDARY SCHOOL EXAMINATION", font=("Arial", 16, "bold"), fill='purple')

    # Certification line
    canvas.create_text(50, 230, anchor='w', text="This is to certify that: ", font=("Arial", 14, "bold"), fill='purple')
    canvas.create_text(250, 230, anchor='w', text=name, font=("Arial", 14, "normal"), fill='black')

    # DOB line
    canvas.create_text(50, 260, anchor='w', text="Date of Birth: ", font=("Arial", 14, "bold"), fill='purple')
    canvas.create_text(180, 260, anchor='w', text=dob, font=("Arial", 14, "normal"), fill='black')

    # School line (after Name and DOB)
    canvas.create_text(50, 290, anchor='w', text="School: ", font=("Arial", 14, "bold"), fill='purple')
    canvas.create_text(130, 290, anchor='w', text=SCHOOL_NAME, font=("Arial", 14, "normal"), fill='black')

    # Table
    table_x1, table_y1 = 50, 330
    table_width, table_height = 700, 180
    canvas.create_rectangle(table_x1, table_y1, table_x1 + table_width, table_y1 + table_height, outline='black', width=2)

    # Column titles
    canvas.create_text(150, 345, text="Subject", font=("Arial", 12, "bold"), fill='purple')
    canvas.create_text(400, 345, text="Marks", font=("Arial", 12, "bold"), fill='purple')
    canvas.create_text(600, 345, text="Grade", font=("Arial", 12, "bold"), fill='purple')

    # Vertical lines
    canvas.create_line(250, table_y1, 250, table_y1 + table_height, fill='black', width=2)
    canvas.create_line(500, table_y1, 500, table_y1 + table_height, fill='black', width=2)

    # Horizontal lines
    row_height = 30
    for i in range(7):
        canvas.create_line(table_x1, table_y1 + (i * row_height), table_x1 + table_width, table_y1 + (i * row_height), fill='black', width=2)

    # Subject rows
    y = 375
    for subject, mark in marks.items():
        grade = convert_marks_to_grade(mark)
        canvas.create_text(150, y, text=subject, font=("Arial", 12))
        canvas.create_text(400, y, text=mark, font=("Arial", 12))
        canvas.create_text(600, y, text=grade, font=("Arial", 12))
        y += 30

    # Totals and Result
    canvas.create_text(50, y + 40, anchor='w', text="Total Marks: ", font=("Arial", 12, "bold"), fill='purple')
    canvas.create_text(170, y + 40, anchor='w', text=f"{total}", font=("Arial", 12, "bold"), fill='black')

    canvas.create_text(50, y + 70, anchor='w', text="Percentage: ", font=("Arial", 12, "bold"), fill='purple')
    canvas.create_text(170, y + 70, anchor='w', text=f"{percent:.2f}%", font=("Arial", 12, "bold"), fill='black')

    canvas.create_text(410, y + 100, anchor='w', text="Result: ", font=("Arial", 14, "bold"), fill='purple')
    canvas.create_text(490, y + 100, anchor='w', text="PASS", font=("Arial", 14, "bold"), fill='black')

# Button action
def on_generate():
    name = name_entry.get().strip()
    dob = dob_entry.get().strip()
    if not name or not dob:
        messagebox.showwarning("Input Error", "Please enter name and DOB.")
        return

    existing = retrieve_from_excel(name)
    if existing is not None:
        marks = {
            'Mathematics': existing['Mathematics'],
            'Science': existing['Science'],
            'English': existing['English'],
            'Social Science': existing['Social Science'],
            'Hindi': existing['Hindi']
        }
        total = existing['Total Marks']
        percent = existing['Percentage']
        messagebox.showinfo("Data Found", "Previous marksheet loaded.")
    else:
        marks = generate_random_marks()
        total, percent = calculate_results(marks)
        save_to_excel(name, dob, marks, total, percent)
        messagebox.showinfo("Generated", "Marksheet generated and saved.")

    show_certificate(name, dob, marks, total, percent)

# GUI Setup
root = tk.Tk()
root.title("Marksheet Generator")
root.geometry("350x250")

tk.Label(root, text="Enter Name:").pack(pady=5)
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Enter Date of Birth (DD-MM-YYYY):").pack(pady=5)
dob_entry = tk.Entry(root)
dob_entry.pack()

tk.Button(root, text="Generate Marksheet", command=on_generate).pack(pady=20)

root.mainloop()


