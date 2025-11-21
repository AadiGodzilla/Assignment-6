def multiplication_table(n, limit):
    for i in range(1, limit+1):
        res = n * i
        print(f"{n} x {i} = {res}")
    print()