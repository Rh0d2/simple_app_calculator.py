# main_calcu_program.py
import tkinter as tk
from tkinter import messagebox
from calcu_functions import CalcuFunctions

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        self.calculator = CalcuFunctions()
        self.create_widgets()

    def create_widgets(self):
        # Title
        tk.Label(self.root, text="Maangas na Calculator", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#333333").pack(pady=20)
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg="#f0f0f0")
        input_frame.pack(pady=10)
        tk.Label(input_frame, text="First Number:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=10)
        self.num1_entry = tk.Entry(input_frame, font=("Arial", 12), width=20, bd=2, relief="solid")
        self.num1_entry.grid(row=0, column=1, padx=10, pady=10)
        tk.Label(input_frame, text="Second Number:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=10)
        self.num2_entry = tk.Entry(input_frame, font=("Arial", 12), width=20, bd=2, relief="solid")
        self.num2_entry.grid(row=1, column=1, padx=10, pady=10)

        # Operations Frame
        operations_frame = tk.Frame(self.root, bg="#f0f0f0")
        operations_frame.pack(pady=20)
        tk.Label(operations_frame, text="Choose Operation:", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=10)
        button_frame = tk.Frame(operations_frame, bg="#f0f0f0")
        button_frame.pack()
        tk.Button(button_frame, text="Addition (+)", width=12, bg="#4CAF50", fg="white").grid(row=0, column=0, padx=5, pady=5)
        tk.Button(button_frame, text="Subtraction (-)", width=12, bg="#2196F3", fg="white").grid(row=0, column=1, padx=5, pady=5)
        tk.Button(button_frame, text="Multiplication (×)", width=12, bg="#FF9800", fg="white").grid(row=1, column=0, padx=5, pady=5)
        tk.Button(button_frame, text="Division (÷)", width=12, bg="#F44336", fg="white").grid(row=1, column=1, padx=5, pady=5)

        # Result Frame
        result_frame = tk.Frame(self.root, bg="#f0f0f0")
        result_frame.pack(pady=20)
        tk.Label(result_frame, text="Result:", font=("Arial", 12, "bold"), bg="#f0f0f0").pack()
        
        # Control Buttons Frame
        control_frame = tk.Frame(self.root, bg="#f0f0f0")
        control_frame.pack(pady=10)
        
        btn_clear = tk.Button(control_frame, text="Clear", font=("Arial", 11), width=10, bg="#9E9E9E", fg="white", bd=0, cursor="hand2")
        btn_clear.grid(row=0, column=0, padx=10)
        
        btn_exit = tk.Button(control_frame, text="Exit", font=("Arial", 11), width=10, bg="#607D8B", fg="white", bd=0, cursor="hand2")
        btn_exit.grid(row=0, column=1, padx=10)

        self.result_label = tk.Label(
            result_frame, 
            text="0", 
            font=("Arial", 18, "bold"), 
            bg="white", 
            fg="#333333", 
            width=25, 
            height=2, 
            bd=2, 
            relief="solid"
        )
        self.result_label.pack(pady=10)

def main():
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()