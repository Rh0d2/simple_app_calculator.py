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