
class Calculator:
    def addision(self):
        print("Add the numbers ")
        number = input("Enter the number: ")
        num_list = number.split() 
        adds = 0
        for i in num_list:
            adds = adds +float(i)
        print(adds)

    def substraction(self):
        print("subsraction the number")
        number = input("Enter the number: ").split()
        num_list = float(number[0])
        for num in number[1:]:
            num_list-=float(num)
        print(num_list)

    def multiplication(self):
        number = input("Enter the number: ").split()
        num = float(number[0])
        for i in number[1:]:
            num = num * float(i)
        print(num)

    def division(self):
        number = input("Enter the number: ").split()
        num = float(number[0])
        for i in number[1:]:
            num =  num / float(i)
        print(num)

    def power(self):
        num = input("Enter the power number: ")
        number = float(num)

        power = input("Enter the number: ")
        pows =  float(power)
        result = pow(number, pows)
        print(result)


c1 = Calculator()

while True:
    print("------ welcome to calculator------")
    print("1. Addition \n2. substraction \n3. multiplication \n4. division \n5. power \n6. EXIT")
    choice = int(input("Enter the number: "))
    if choice == 1:
        c1.addision()
    elif choice ==2:
        c1.substraction()
    elif choice ==3:
        c1.multiplication()
    elif choice == 4:
        c1.division()
    elif choice == 5:
        c1.power()
    else:
        print("EXIT")
    
