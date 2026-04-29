class BaseCalculator:
    def __init__(self):
        self.result = 0
    def get_result(self):
        return self.result

class CalcuFunctions(BaseCalculator):
    """Calculator functions class with arithmetic operations"""
    def __init__(self):
        super().__init__()
    
    def add(self, num1, num2):
        """Add two numbers"""
        self.result = float(num1) + float(num2)
        return self.result
    def subtract(self, num1, num2):
        """Subtract two numbers"""
        self.result = float(num1) - float(num2)
        return self.result
    
    def multiply(self, num1, num2):
        """Multiply two numbers"""
        self.result = float(num1) * float(num2)
        return self.result
    def divide(self, num1, num2):
        """Divide two numbers"""
        if float(num2) == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        self.result = float(num1) / float(num2)
        return self.result
    
    def validate_input(self, num1, num2):
        """Validate if inputs are numbers"""
        try:
            float(num1)
            float(num2)
            return True
        except ValueError:
            return False