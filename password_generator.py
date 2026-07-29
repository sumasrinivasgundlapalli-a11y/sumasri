import tkinter as tk
from tkinter import messagebox
import secrets
import string
import pyperclip


class PasswordGenerator:

    def __init__(self, root):
        self.root = root
        self.root.title("Secure Password Generator")
        self.root.geometry("500x600")
        self.root.resizable(False, False)

        self.history = []

        # Character options
        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.number_var = tk.BooleanVar(value=True)
        self.symbol_var = tk.BooleanVar(value=False)
        self.ambiguous_var = tk.BooleanVar(value=False)

        # Password length
        tk.Label(
            root,
            text="Password Length",
            font=("Arial", 12, "bold")
        ).pack(pady=5)

        self.length = tk.IntVar(value=12)

        tk.Scale(
            root,
            from_=8,
            to=50,
            orient="horizontal",
            variable=self.length,
            length=300
        ).pack()


        # Character selection
        tk.Label(
            root,
            text="Character Types",
            font=("Arial", 12, "bold")
        ).pack(pady=10)


        tk.Checkbutton(
            root,
            text="Uppercase Letters",
            variable=self.upper_var
        ).pack()

        tk.Checkbutton(
            root,
            text="Lowercase Letters",
            variable=self.lower_var
        ).pack()

        tk.Checkbutton(
            root,
            text="Numbers",
            variable=self.number_var
        ).pack()

        tk.Checkbutton(
            root,
            text="Symbols",
            variable=self.symbol_var
        ).pack()


        tk.Checkbutton(
            root,
            text="Exclude Ambiguous Characters (0,O,l,1)",
            variable=self.ambiguous_var
        ).pack(pady=5)


        # Password display
        self.password_box = tk.Entry(
            root,
            font=("Arial", 14),
            width=35,
            justify="center"
        )

        self.password_box.pack(pady=15)


        # Buttons
        tk.Button(
            root,
            text="Generate Password",
            command=self.generate,
            width=20
        ).pack(pady=5)


        tk.Button(
            root,
            text="Copy to Clipboard",
            command=self.copy_password,
            width=20
        ).pack()


        # Strength
        self.strength_label = tk.Label(
            root,
            text="Strength: ",
            font=("Arial", 12)
        )

        self.strength_label.pack(pady=10)


        # History
        tk.Label(
            root,
            text="Generation History (Last 5)",
            font=("Arial", 12, "bold")
        ).pack()


        self.history_box = tk.Listbox(
            root,
            width=45,
            height=6
        )

        self.history_box.pack(pady=5)



    def get_characters(self):

        chars = ""

        if self.upper_var.get():
            chars += string.ascii_uppercase

        if self.lower_var.get():
            chars += string.ascii_lowercase

        if self.number_var.get():
            chars += string.digits

        if self.symbol_var.get():
            chars += string.punctuation


        if self.ambiguous_var.get():

            for ch in "0Ol1":
                chars = chars.replace(ch, "")

        return chars



    def generate(self):

        length = self.length.get()


        selected = [
            self.upper_var.get(),
            self.lower_var.get(),
            self.number_var.get(),
            self.symbol_var.get()
        ]


        if length < 8:
            messagebox.showerror(
                "Error",
                "Password length must be at least 8"
            )
            return


        if sum(selected) < 2:
            messagebox.showerror(
                "Error",
                "Select at least two character types"
            )
            return



        password_chars = []
        pools = []


        if self.upper_var.get():
            pools.append(string.ascii_uppercase)

        if self.lower_var.get():
            pools.append(string.ascii_lowercase)

        if self.number_var.get():
            pools.append(string.digits)

        if self.symbol_var.get():
            pools.append(string.punctuation)


        # Remove ambiguous characters
        if self.ambiguous_var.get():

            pools = [
                ''.join(
                    c for c in pool
                    if c not in "0Ol1"
                )
                for pool in pools
            ]


        # Guarantee each selected category exists
        for pool in pools:
            password_chars.append(
                secrets.choice(pool)
            )


        all_chars = self.get_characters()


        while len(password_chars) < length:
            password_chars.append(
                secrets.choice(all_chars)
            )


        # Secure shuffle
        for i in range(len(password_chars)):
            j = secrets.randbelow(len(password_chars))

            password_chars[i], password_chars[j] = (
                password_chars[j],
                password_chars[i]
            )


        password = ''.join(password_chars)


        self.password_box.delete(0, tk.END)
        self.password_box.insert(0, password)


        self.update_strength(password)


        self.save_history(password)


        # Auto copy
        pyperclip.copy(password)



    def update_strength(self, password):

        length = len(password)

        diversity = 0

        if any(c.isupper() for c in password):
            diversity += 1

        if any(c.islower() for c in password):
            diversity += 1

        if any(c.isdigit() for c in password):
            diversity += 1

        if any(c in string.punctuation for c in password):
            diversity += 1



        if length >= 16 and diversity >= 3:
            strength = "Strong"

        elif length >= 10 and diversity >= 2:
            strength = "Medium"

        else:
            strength = "Weak"


        self.strength_label.config(
            text=f"Strength: {strength}"
        )



    def copy_password(self):

        password = self.password_box.get()

        if password:
            pyperclip.copy(password)
            messagebox.showinfo(
                "Copied",
                "Password copied to clipboard"
            )



    def save_history(self, password):

        self.history.append(password)

        if len(self.history) > 5:
            self.history.pop(0)


        self.history_box.delete(
            0,
            tk.END
        )

        for item in reversed(self.history):
            self.history_box.insert(
                tk.END,
                item
            )




# Run Application

root = tk.Tk()

app = PasswordGenerator(root)

root.mainloop()