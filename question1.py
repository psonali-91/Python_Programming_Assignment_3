# Write a function who accepts two number and returna thier multiplication


def multiplication(No1,No2):
    result=0
    result= No1 * No2
    return result


def main():
    value1 = int(input("first number :"))
    value2 = int(input("second number :"))

    multi = multiplication(value1, value2 )
    print("Multiplication of these two :", multi)


if __name__ == "__main__":
    main()



"""
Output:

first number :12
second number :2
Multiplication of these two : 24

"""