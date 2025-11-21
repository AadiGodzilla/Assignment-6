from mtable import multiplication_table

def main():
    try:
        n = int(input("Enter the number for the multiplication table: "))
        limit = int(input("Enter the amount of multiplcation for that number: "))
        multiplication_table(n, limit)
    except ValueError:
        print("Inputs can only have integer value")

main()