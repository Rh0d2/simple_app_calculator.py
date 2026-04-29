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
        tk.Label(self.root, text="Maangas na Calculator", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#333333").pack(pady=20)
        input_frame = tk.Frame(self.root, bg="#f0f0f0")
        input_frame.pack(pady=10)
        tk.Label(input_frame, text="First Number:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.num1_entry = tk.Entry(input_frame, font=("Arial", 12), width=20, bd=2, relief="solid")
        self.num1_entry.grid(row=0, column=1, padx=10, pady=10)
        tk.Label(input_frame, text="Second Number:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.num2_entry = tk.Entry(input_frame, font=("Arial", 12), width=20, bd=2, relief="solid")
        self.num2_entry.grid(row=1, column=1, padx=10, pady=10)
        
        operations_frame = tk.Frame(self.root, bg="#f0f0f0")
        operations_frame.pack(pady=20)
        tk.Label(operations_frame, text="Choose Operation:", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=10)
        button_frame = tk.Frame(operations_frame, bg="#f0f0f0")
        button_frame.pack()
        
        btn_add = tk.Button(button_frame, text="Addition (+)", width=12, bg="#4CAF50", fg="white", command=self.perform_addition)
        btn_add.grid(row=0, column=0, padx=5, pady=5)
        btn_subtract = tk.Button(button_frame, text="Subtraction (-)", width=12, bg="#2196F3", fg="white", command=self.perform_subtraction)
        btn_subtract.grid(row=0, column=1, padx=5, pady=5)
        btn_multiply = tk.Button(button_frame, text="Multiplication (×)", width=12, bg="#FF9800", fg="white", command=self.perform_multiplication)
        btn_multiply.grid(row=1, column=0, padx=5, pady=5)
        btn_divide = tk.Button(button_frame, text="Division (÷)", width=12, bg="#F44336", fg="white", command=self.perform_division)
        btn_divide.grid(row=1, column=1, padx=5, pady=5)
        
        result_frame = tk.Frame(self.root, bg="#f0f0f0")
        result_frame.pack(pady=20)
        tk.Label(result_frame, text="Result:", font=("Arial", 12, "bold"), bg="#f0f0f0").pack()
        self.result_label = tk.Label(result_frame, text="0", font=("Arial", 18, "bold"), bg="white", fg="#333333", width=25, height=2, bd=2, relief="solid")
        self.result_label.pack(pady=10)
        
        control_frame = tk.Frame(self.root, bg="#f0f0f0")
        control_frame.pack(pady=10)
        btn_clear = tk.Button(control_frame, text="Clear", width=10, bg="#9E9E9E", fg="white", command=self.clear_fields)
        btn_clear.grid(row=0, column=0, padx=10)
        btn_exit = tk.Button(control_frame, text="Exit", width=10, bg="#607D8B", fg="white", command=self.exit_program)
        btn_exit.grid(row=0, column=1, padx=10)

    def get_input_values(self):
        num1 = self.num1_entry.get().strip()
        num2 = self.num2_entry.get().strip()
        if not num1 or not num2:
            messagebox.showerror("Input Error", "Please enter both numbers!")
            return None, None
        return num1, num2

    # --- UPDATED MATH METHODS TO INCLUDE ask_try_again ---
    def perform_addition(self):
        num1, num2 = self.get_input_values()
        if num1 is not None:
            try:
                result = self.calculator.add(num1, num2) 
                self.result_label.config(text=f"{result}")
                self.ask_try_again()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def perform_subtraction(self):
        num1, num2 = self.get_input_values()
        if num1 is not None:
            try:
                result = self.calculator.subtract(num1, num2)
                self.result_label.config(text=f"{result}")
                self.ask_try_again()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def perform_multiplication(self):
        num1, num2 = self.get_input_values()
        if num1 is not None:
            try:
                result = self.calculator.multiply(num1, num2)
                self.result_label.config(text=f"{res}") # Keep res as per source logic if needed
                self.result_label.config(text=f"{result}")
                self.ask_try_again()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def perform_division(self):
        num1, num2 = self.get_input_values()
        if num1 is not None:
            try:
                result = self.calculator.divide(num1, num2)
                self.result_label.config(text=f"{result}")
                self.ask_try_again()
            except ZeroDivisionError as e:
                messagebox.showerror("Division Error", str(e))
            except Exception as e:
                messagebox.showerror("Error", str(e))

    # --- TRY AGAIN METHOD ADDED HERE ---
    def ask_try_again(self):
        """Prompt user for another round"""
        if messagebox.askyesno("Try Again?", "Do you want to perform another calculation?"):
            self.clear_fields()
        else:
            messagebox.showinfo("Thank you!", "Thank you for using the calculator!")
            self.root.quit()

    def clear_fields(self):
        self.num1_entry.delete(0, tk.END)
        self.num2_entry.delete(0, tk.END)
        self.result_label.config(text="0")
        self.num1_entry.focus()

    def exit_program(self):
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            messagebox.showinfo("Thank you!", "Thank you!")
            self.root.quit()

def main():
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()