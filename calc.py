from operators import add, subtract, multiply, divide

def main():
    while True:
        while True:
            try:
                first_number = int(input("enter first number"))
                break
            except ValueError:
                print('enter a valid number')

        operator = input("enter operator")

        while True:
            try:
                second_number = int(input("enter second number"))
                break
            except ValueError:
                print('enter a valid number')

        if operator=="+":
            print(add(first_number,second_number))
        elif operator=="-":
            print(subtract(first_number,second_number))
        elif operator=="*":
            print(multiply(first_number,second_number))
        elif operator=="/":
            divide(first_number,second_number)
        else:
            print('use a valid operator')

        print('1.perform another operation')
        print('2.Exit calculator')
        while True:
            try:
                choice = int(input("enter your choice"))
                if choice == 1:
                    break

                elif choice == 2:
                    print('Goodbye')
                    break
                else:
                    print('pick a valid choice')
            except ValueError:
                print('pick a valid choice')
        if choice == 1:
            continue
        if choice == 2:
            break



main()





