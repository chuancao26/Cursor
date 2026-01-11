def calculate(op, num1, num2):
    """
    Realiza una operación matemática básica entre dos números.
    """
    try:
        num1 = float(num1)
        num2 = float(num2)
    except ValueError:
        return "Error: Entradas deben ser números."

    if op == 'suma':
        return num1 + num2
    elif op == 'resta':
        return num1 - num2
    elif op == 'multiplicacion':
        return num1 * num2
    elif op == 'division':
        if num2 == 0:
            return "Error: División por cero."
        return num1 / num2
    else:
        return "Error: Operación no válida."
