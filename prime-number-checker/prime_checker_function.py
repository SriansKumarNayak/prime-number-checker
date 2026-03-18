print("=== Prime Number Checker ===")

def prime():
    num = int(input("Enter the number you want to check: "))
    if num <= 1:
            print(num, "is not a prime number!")
    else:
        for i in range(2, num):
            if num % i == 0:
                print(num, "is not a prime number!")
                break
        else :
            print(num, "is a prime number")
                
while True:
    prime()
    a = input("Do you want to continue (YES/NO): ")
    if a.lower() == 'yes':
        continue
    elif a.lower() == 'no':
        print("Thank You!")
        break
    else:
        print("Invalid input, continuing...")