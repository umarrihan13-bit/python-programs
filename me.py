input("left shift doubles, right shift halves. press enter")
print(" 3 << 1 = ", 3 << 1, " 12 >> 1 = ", 12 >> 1)
print(" 3 << 2 = ", 3 << 2, " 12 >> 2 = ", 12 >> 2)

n = int(input("Enter a number ( try 3 or 7): "))
guess = input("after left shift of " +str(n) + " << 2? ")
input("left shift by 2 multiplies by 4. press enter")
print("", n, "<< 2 = ", n << 2, "your guess", guess)