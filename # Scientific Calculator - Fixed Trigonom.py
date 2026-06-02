# Scientific Calculator - Fixed Trigonometric Functions
import tkinter as tk
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("450x600")
        
        self.expression = ""
        self.equation = tk.StringVar()
        self.equation.set("0")
        
        self.create_calculator()
    
    def create_calculator(self):
        # Display
        display_frame = tk.Frame(self.root, bg="#2c3e50", padx=10, pady=20)
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        self.display = tk.Entry(
            display_frame,
            textvariable=self.equation,
            font=("Arial", 24),
            bd=10,
            width=18,
            justify="right"
        )
        self.display.pack(fill=tk.BOTH, expand=True)
        self.display.config(bg="white", fg="#2c3e50")
        
        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg="#34495e")
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        buttons = [
            ("sin", "#e74c3c"), ("cos", "#e74c3c"), ("tan", "#e74c3c"), ("π", "#e74c3c"), ("√", "#e74c3c"),
            ("log", "#e74c3c"), ("ln", "#e74c3c"), ("^", "#e74c3c"), ("(", "#e74c3c"), (")", "#e74c3c"),
            ("7", "#3498db"), ("8", "#3498db"), ("9", "#3498db"), ("DEL", "#e67e22"), ("CLR", "#e74c3c"),
            ("4", "#3498db"), ("5", "#3498db"), ("6", "#3498db"), ("×", "#2ecc71"), ("÷", "#2ecc71"),
            ("1", "#3498db"), ("2", "#3498db"), ("3", "#3498db"), ("+", "#2ecc71"), ("-", "#2ecc71"),
            ("0", "#3498db"), (".", "#3498db"), ("RND", "#9b59b6"), ("=", "#27ae60"), ("EXP", "#9b59b6"),
        ]
        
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
                command=lambda text=button_text: self.on_button_click(text)
            )
            button.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")
            col += 1
            if col > 4:
                col = 0
                row += 1
        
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
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "RND":
            try:
                if current and current != "0" and current != "Error":
                    result = round(float(current), 2)
                    self.equation.set(str(result))
                    self.expression = str(result)
                else:
                    self.equation.set("Error")
            except:
                self.equation.set("Error")
        elif char == "sin":
            try:
                if current and current != "0" and current != "Error":
                    value = float(current)
                    result = math.sin(math.radians(value))
                    self.equation.set(f"{result:.10f}")
                    self.expression = str(result)
                else:
                    self.equation.set("Error")
                    self.expression = ""
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "cos":
            try:
                if current and current != "0" and current != "Error":
                    value = float(current)
                    result = math.cos(math.radians(value))
                    self.equation.set(f"{result:.10f}")
                    self.expression = str(result)
                else:
                    self.equation.set("Error")
                    self.expression = ""
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "tan":
            try:
                if current and current != "0" and current != "Error":
                    value = float(current)
                    result = math.tan(math.radians(value))
                    self.equation.set(f"{result:.10f}")
                    self.expression = str(result)
                else:
                    self.equation.set("Error")
                    self.expression = ""
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "√":
            try:
                if current and current != "0" and current != "Error":
                    value = float(current)
                    if value < 0:
                        self.equation.set("Error")
                        self.expression = ""
                    else:
                        result = math.sqrt(value)
                        self.equation.set(f"{result:.10f}")
                        self.expression = str(result)
                else:
                    self.equation.set("Error")
                    self.expression = ""
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "log":
            try:
                if current and current != "0" and current != "Error":
                    value = float(current)
                    if value <= 0:
                        self.equation.set("Error")
                        self.expression = ""
                    else:
                        result = math.log10(value)
                        self.equation.set(f"{result:.10f}")
                        self.expression = str(result)
                else:
                    self.equation.set("Error")
                    self.expression = ""
            except:
                self.equation.set("Error")
                self.expression = ""
        elif char == "ln":
            try:
                if current and current != "0" and current != "Error":
                    value = float(current)
                    if value <= 0:
                        self.equation.set("Error")
                        self.expression = ""
                    else:
                        result = math.log(value)
                        self.equation.set(f"{result:.10f}")
                        self.expression = str(result)
                else:
                    self.equation.set("Error")
                    self.expression = ""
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
            self.equation.set(current + "**")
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