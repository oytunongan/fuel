while True:
    try:
        fraction = input("Fraction: ")
        x, y = fraction.split("/")
        if x.isdigit() and y.isdigit():
            x = int(x)
            y = int(y)
            if 0.00 <= (x / y) <= 0.01:
                print("E")
                break
            elif 0.99 <= (x / y) <= 1.00:
                print("F")
                break
            elif (x / y) > 1.00:
                pass
            else:
                print(f"{round((x / y) * 100)}%")
                break
    except (ValueError, ZeroDivisionError):
        pass




