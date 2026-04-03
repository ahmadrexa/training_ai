def calculator():
    a = float(input("no.1"))
    b = float(input("no.2"))

    op = input("operation (+,-,/,*)")

    if op == "+":
        result = a+b
    elif op == "-":
        result = a-b
    elif op == "*":
        result = a*b
    elif op == "/":
        if b==0:
            print("Can not be divided by 0")
        result = a / b
    else:
        print("invalid entry")
    print("Result:", result)
calculator()

