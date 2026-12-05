input("power of 4: n % 3 == 1 power of 8: n % 7 == 1. Press enter")
print(" 16 binary:", bin(16)[2:], " 16 % 3 = ", 16 % 3, " power of 4: yes")
print(" 16 binary:", bin(8)[2:], " 8 % 7 = ", 8 % 7, " power of 8: yes")

n = int(input("Enter a number (try 64 or 32)l:"))
guess = input("is " + str(n) + " a power of 4 or 8? (y/n): ")
input("check: n > 0 and (n & (n - 1)) == 0 and (n % 3 == 1 ")
if is_pow4:
    print(" ", n, "binary: ", bin(n)[2:], "power of 4: yes your guess: " + guess)
else:
    print(" ", n, "binary: ", bin(n)[2:], "power of 4: no your guess: " + guess)  