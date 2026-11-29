def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero.")
    return a / b


def mod(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero")
    return a % b


def power(a, b):
	if a == 0 and b == -1:
		raise ZeroDivisionError("Division by zero.")
	return a ** b 

