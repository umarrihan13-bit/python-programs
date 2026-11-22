n = int(input("Enter a number(try 5 or 12): "))
guess = input("Guess the binary: ")

input("binary. press enter")
print("decimal: ", n, "->binary: ", bin(n)[2:])
print("Your guess: ", guess)

input("your guess:" guess)

input("And - both bits must be 1. press enter")
print(" 12 =" bin(12)[2:])
print(" 10 =" bin(10)[2:])
print(" 12 & 10 = ", 12 & 10)

input("OR - at least one bit must be 1. press enter")
print(" 12 | 10=", 12 | 10)      