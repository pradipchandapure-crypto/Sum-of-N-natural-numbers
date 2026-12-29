# A simple program to find sum of N natuaral numbers

n = int(input("Enter the number : "))

if n > 0 :

    sum = n*(n+1)/2
    print(f"The sum of {n} natural numbers is {sum:.0f}")

else :
    print("Please enter the positive number")