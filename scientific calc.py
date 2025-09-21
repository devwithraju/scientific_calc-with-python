import tkinter as tk
from math import sin, cos, tan, log, sqrt, exp

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.entry = tk.Entry(root, width=35, borderwidth=5)
        self.entry.grid(row=0, column=0, columnspan=4)
        self.create_buttons()

    def create_buttons(self):
        buttons = [
            '7', '8', '9', '/', 
            '4', '5', '6', '*', 
            '1', '2', '3', '-', 
            '0', '.', '=', '+'
        ]

        row_val = 1
        col_val = 0

        for button in buttons:
            tk.Button(self.root, text=button, width=5, command=lambda button=button: self.click_button(button)).grid(row=row_val, column=col_val)
            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

        # Scientific buttons
        tk.Button(self.root, text="sin", width=5, command=lambda: self.click_button("sin")).grid(row=row_val, column=0)
        tk.Button(self.root, text="cos", width=5, command=lambda: self.click_button("cos")).grid(row=row_val, column=1)
        tk.Button(self.root, text="tan", width=5, command=lambda: self.click_button("tan")).grid(row=row_val, column=2)
        tk.Button(self.root, text="log", width=5, command=lambda: self.click_button("log")).grid(row=row_val, column=3)

        row_val += 1

        tk.Button(self.root, text="sqrt", width=5, command=lambda: self.click_button("sqrt")).grid(row=row_val, column=0)
        tk.Button(self.root, text="exp", width=5, command=lambda: self.click_button("exp")).grid(row=row_val, column=1)
        tk.Button(self.root, text="C", width=5, command=self.clear_entry).grid(row=row_val, column=2)
        tk.Button(self.root, text="DEL", width=5, command=self.delete_char).grid(row=row_val, column=3)

    def click_button(self, button):
        if button == '=':
            try:
                result = eval(self.entry.get())
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except Exception:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")
        elif button in ["sin", "cos", "tan", "log", "sqrt", "exp"]:
            try:
                value = eval(self.entry.get())
                if button == "sin":
                    result = sin(value)
                elif button == "cos":
                    result = cos(value)
                elif button == "tan":
                    result = tan(value)
                elif button == "log":
                    result = log(value)
                elif button == "sqrt":
                    result = sqrt(value)
                elif button == "exp":
                    result = exp(value)
                
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except Exception:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")
        else:
            self.entry.insert(tk.END, button)

    def clear_entry(self):
        self.entry.delete(0, tk.END)

    def delete_char(self):
        current = self.entry.get()
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, current[:-1])

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()

import math

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Cannot divide by zero"
    return x / y
