add = lambda a, b: a + b
sub = lambda a, b: a - b
mul = lambda a, b: a * b
div = lambda a, b: a / b

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == '+':
    result = add(x, y)
elif op == '-':
    result = sub(x, y)
elif op == '*':
    result = mul(x, y)
elif op == '/':
    result = div(x, y)
else:
    result = "Invalid operator"

print("Result:", result)
