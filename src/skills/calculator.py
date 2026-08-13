import math

def calculator(operation:str, num1:float, num2:float = 0.0) -> float :
    """
    Useful for doing simple one or two numbers arithmetic operations
    Call this when the user asks an arithmetic question
    """
    if operation == "+" :
        return num1 + num2
    elif operation == "-" :
        return num1 - num2
    elif operation == "*" :
        return num1 * num2
    elif operation == "/" :
        return num1 / num2
    elif operation == "**" :
        return num1 ** num2
    elif operation == "sqrt" :
        return math.sqrt(num1)
    else :
        return 0