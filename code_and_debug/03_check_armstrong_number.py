# Python program to check if the number is an Armstrong number or not
# An Armstrong number of order n is an integer such that the sum of its digits raised to the power n is equal to the number itself.

# n = 153

# logic
# 153 = 1^3 + 5^3 + 3^3 
#     = 1 + 125 + 27 
#     = 153 (Armstrong number)

# 1634 = 1^4 + 6^4 + 3^4 + 4^4 
#     = 1 + 1296 + 81 + 256 
#     = 1634 (Armstrong number)

# 123 = 1^3 + 2^3 + 3^3 
#     = 1 + 8 + 27 
#     = 36 (Not an Armstrong number)




n = 153

num = n

total = 0

while num > 0:

    nod = len(str(n))

    ld = num % 10

    total = total + (ld ** nod)

    num = num // 10


# display the result

if total == n:
    print(f"{n} is an Armstrong number")
else:
    print(f"{n} is not an Armstrong number")


# TC = O(log10(N))
# SC = O(1)