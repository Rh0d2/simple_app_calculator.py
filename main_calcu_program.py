# main_calcu_program.py
import tkinter as tk
from tkinter import messagebox
from calcu_functions import CalcuFunctions

class CalculatorApp:
    """Main Calculator Application Class"""
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        self.calculator = CalcuFunctions()
        
        # Call the widget setup
        self.create_widgets()

    def create_widgets(self):
        """Create the input section of the GUI"""
        # Title
        tk.Label(
            self.root, 
            text="Simple Calculator", 
            font=("Arial", 20, "bold"), 
            bg="#f0f0f0", 
            fg="#333333"
        ).pack(pady=20)
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg="#f0f0f0")
        input_frame.pack(pady=10)
        
        # First Number Entry
        tk.Label(input_frame, text="First Number:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=10)
        self.num1_entry = tk.Entry(input_frame, font=("Arial", 12), width=20, bd=2, relief="solid")
        self.num1_entry.grid(row=0, column=1, padx=10, pady=10)
        
        # Second Number Entry
        tk.Label(input_frame, text="Second Number:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=10)
        self.num2_entry = tk.Entry(input_frame, font=("Arial", 12), width=20, bd=2, relief="solid")
        self.num2_entry.grid(row=1, column=1, padx=10, pady=10)

def main():
    """Main function to run the calculator application"""
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()