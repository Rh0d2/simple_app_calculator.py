import tkinter as tk

class CalculatorApp:
    """Main Calculator Application Class"""
    def __init__(self, root):
        self.root = root
        self.root.title("Maangas na Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")

def main():
    """Main function to run the calculator application"""
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()