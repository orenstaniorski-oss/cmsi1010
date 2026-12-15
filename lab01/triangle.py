while True:
    x = input("Welcome: ")
    try:
        if not (0 <= len(x) <= 10):
            raise ValueError
        for i in range(len(x)):
            print("x")
    except ValueError:
        print("input a valid string length")
        continue 
    break 


