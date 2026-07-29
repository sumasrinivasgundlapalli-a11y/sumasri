import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt
def create_database():
    try:
        conn = sqlite3.connect("bmi_records.db")
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS bmi_records(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            weight REAL,
            height REAL,
            bmi REAL,
            category TEXT,
            date TEXT
        )
        """)

        conn.commit()
        conn.close()

    except sqlite3.Error as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )


def save_record(username, weight, height, bmi, category):
    try:
        conn = sqlite3.connect("bmi_records.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO bmi_records
            (username, weight, height, bmi, category, date)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                username,
                weight,
                height,
                bmi,
                category,
                datetime.now().strftime("%Y-%m-%d")
            )
        )

        conn.commit()
        conn.close()

    except sqlite3.Error as e:
        messagebox.showerror(
            "Save Error",
            str(e)
        )


def calculate_bmi():
    try:
        username = name_entry.get()

        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if username == "":
            messagebox.showerror(
                "Error",
                "Enter user name"
            )
            return

        if weight <= 0 or height <= 0:
            messagebox.showerror(
                "Error",
                "Weight and height must be positive"
            )
            return

        bmi = weight / (height * height)

        if bmi < 18.5:
            category = "Underweight"
            color = "blue"

        elif bmi < 25:
            category = "Normal"
            color = "green"

        elif bmi < 30:
            category = "Overweight"
            color = "orange"

        else:
            category = "Obese"
            color = "red"

        result_label.config(
            text=f"BMI: {bmi:.2f}\n{category}",
            fg=color
        )

        save_record(
            username,
            weight,
            height,
            bmi,
            category
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Enter valid numeric values"
        )


def show_graph():

    username = name_entry.get()

    try:
        conn = sqlite3.connect(
            "bmi_records.db"
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT date, bmi 
            FROM bmi_records
            WHERE username=?
            ORDER BY id
            """,
            (username,)
        )

        records = cursor.fetchall()

        conn.close()

        if len(records) == 0:
            messagebox.showinfo(
                "No Data",
                "No records found for this user"
            )
            return

        dates = []
        values = []

        for row in records:
            dates.append(row[0])
            values.append(row[1])

        plt.figure(
            figsize=(7,4)
        )

        plt.plot(
            dates,
            values,
            marker="o"
        )

        plt.title(
            f"BMI Trend - {username}"
        )

        plt.xlabel(
            "Date"
        )

        plt.ylabel(
            "BMI"
        )

        plt.xticks(
            rotation=45
        )

        plt.grid()

        plt.tight_layout()

        plt.show()

    except sqlite3.Error as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )


root = tk.Tk()

root.title(
    "BMI Calculator"
)

root.geometry(
    "450x500"
)

root.resizable(
    False,
    False
)

create_database()


tk.Label(
    root,
    text="User Name",
    font=("Arial",12)
).pack(pady=5)


name_entry = tk.Entry(
    root,
    width=30
)

name_entry.pack()


tk.Label(
    root,
    text="Weight (kg)",
    font=("Arial",12)
).pack(pady=5)


weight_entry = tk.Entry(
    root,
    width=30
)

weight_entry.pack()


tk.Label(
    root,
    text="Height (m)",
    font=("Arial",12)
).pack(pady=5)


height_entry = tk.Entry(
    root,
    width=30
)

height_entry.pack()


tk.Button(
    root,
    text="Calculate BMI",
    command=calculate_bmi,
    width=20
).pack(pady=15)


result_label = tk.Label(
    root,
    text="BMI Result",
    font=("Arial",16,"bold")
)

result_label.pack(
    pady=10
)


tk.Button(
    root,
    text="Show BMI Trend",
    command=show_graph,
    width=20
).pack(
    pady=10
)


root.mainloop()