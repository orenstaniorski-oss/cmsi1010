def sum_of_digits(n):
    if not (type(n) is int and n>0):
        raise ValueError("")
    return n if n<=10 else sum_of_digits(n // 10) + (n % 10)

def print_count_down(n):
    for count in range(n,1):
