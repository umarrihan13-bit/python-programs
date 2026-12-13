input("a set with n elements: has 2^n subsets. press enter")
print(" 3 elements 2^3 =", 2**3, "subsets")
print(" mask 5 = binary", bin(5)[2:], "selects positions 0 and 2")

n = int(input("enter number of elements(try4 or 5):"))
guess = input("how many subsets does a set of " + str(n) + " elements have? ")
input("each element is in or out - 2 choices per elements. press enter")
print(" ", n, "elements subsets:", 2**n, "your guess:", guess)