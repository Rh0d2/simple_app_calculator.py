# main_calcu_program.py
import tkinter as tk
from tkinter import messagebox

# FIX: Added the 's' to calcu_functions
from calcu_functions import CalcuFunctions 

class CalculatorApp:
    """Main Calculator Application Class"""
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # Now this will work
        self.calculator = CalcuFunctions()

def main():
    """Main function to run the calculator application"""
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()