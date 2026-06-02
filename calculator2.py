# Scientific Calculator with GUI using tkinter
import tkinter as tk
from tkinter import messagebox
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("450x600")
        self.root.resizable(False, False)
        
        self.expression = ""
        self.equation = tk.StringVar()
        self.equation.set("0")
        
        self.create_calculator()
    
    def create_calculator(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg="#2c3e50", padx=10, pady=20)
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        # Display entry
        self.display = tk.Entry(
            display_frame,
            textvariable=self.equation,
            font=("Arial", 24),
            bd=10,
            insertwidth=4,
            width=18,
            borderwidth=4,
            justify="right"
        )
        self.display.pack(fill=tk.BOTH, expand=True)
        self.display.config(bg="white", fg="#2c3e50")
        
        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg="#34495e")
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button layout
        buttons = [
            # Row 1 - Scientific functions
            ("sin", "#e74c3c"), ("cos", "#e74c3c"), ("tan", "#e74c3c"), ("π", "#e74c3c"), ("√", "#e74c3c"),
            # Row 2 - Scientific functions
            ("log", "#e74c3c"), ("ln", "#e74c3c"), ("^", "#e74c3c"), ("(", "#e74c3c"), (")", "#e74c3c"),
            # Row 3
            ("7", "#3498db"), ("8", "#3498db"), ("9", "#3498db"), ("DEL", "#e67e22"), ("CLR", "#e74c3c"),
            # Row 4
            ("4", "#3498db"), ("5", "#3498db"), ("6", "#3498db"), ("×", "#2ecc71"), ("÷", "#2ecc71"),
            # Row 5
            ("1", "#3498db"), ("2", "#3498db"), ("3", "#3498db"), ("+", "#2ecc71"), ("-", "#2ecc71"),
            # Row 6
            ("0", "#3498db"), (".", "#3498db"), ("RND", "#9b59b6"), ("=", "#27ae60"), ("EXP", "#9b59b6"),
        ]
        
        # Create buttons in a grid
        row = 0
        col = 0
        for button_text, color in buttons:
            button = tk.Button(
                buttons_frame,
                text=button_text,
                font=("Arial", 16, "bold"),
                bd=5,
                width=4,
                height=2,
                bg=color,
                fg="white",
                activebackground=color,
                activeforeground="white",
                command=lambda text=button_text: self.on_button_click(text)
            )
            button.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")
            
            col += 1
            if col > 4:
                col = 0
                row += 1
        
        # Configure grid weights
        for i in range(6):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(5):
            buttons_frame.grid_columnconfigure(i, weight=1)
    
    def on_button_click(self, char):
        current = self.equation.get()
        
        if char == "CLR":
            self.expression = ""
            self.equation.set("0")
        elif char == "DEL":
            if len(current) > 1:
                self.expression = current[:-1]
                self.equation.set(self.expression if self.expression else "0")
            else:
                self.expression = ""
                self.equation.set("0")
        elif char == "=":
            try:
                result = self.calculate_expression()
                self.equation.set(result)
                self.expression = str(result)
            except Exception as e:
                self.equation.set("Error")
                self.expression = ""
        elif char == "RND":
            try:
                result = float(current)
                rounded = round(result, 2)
                self.equation.set(str(rounded))
                self.expression = str(rounded)
            except:
                self.equation.set("Error")
        elif char == "sin":
            try:
                result = math.sin(math.radians(float(current)))
                self.equation.set(f"{result:.10f}")
                self.expression = str(result)
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "cos":
            try:
                result = math.cos(math.radians(float(current)))
                self.equation.set(f"{result:.10f}")
                self.expression = str(result)
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "tan":
            try:
                result = math.tan(math.radians(float(current)))
                self.equation.set(f"{result:.10f}")
                self.expression = str(result)
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "√":
            try:
                result = math.sqrt(float(current))
                self.equation.set(f"{result:.10f}")
                self.expression = str(result)
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "log":
            try:
                result = math.log10(float(current))
                self.equation.set(f"{result:.10f}")
                self.expression = str(result)
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "ln":
            try:
                result = math.log(float(current))
                self.equation.set(f"{result:.10f}")
                self.expression = str(result)
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "π":
            self.expression = str(math.pi)
            self.equation.set(f"{math.pi:.10f}")
        elif char == "^":
            self.expression = current + "**"
            self.equation.set(current + "**")
        elif char == "EXP":
            self.expression = current + "*10**"
            self.equation.set(current + "*10**")
        else:
            if current == "0" and char not in [".", "+", "-", "*", "/"]:
                self.expression = char
            else:
                self.expression = current + char
            self.equation.set(self.expression)
    
    def calculate_expression(self):
        try:
            expr = self.expression.replace("×", "*").replace("÷", "/")
            result = eval(expr)
            return f"{result:.10f}" if isinstance(result, float) else str(result)
        except ZeroDivisionError:
            raise Exception("Division by zero")
        except:
            raise Exception("Invalid expression")

if __name__ == "__main__":
    root = tk.Tk()
    calculator = ScientificCalculator(root)
    root.mainloop()
