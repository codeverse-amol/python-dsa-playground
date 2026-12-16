## Check if a number is palindrome or not


# n = 1234

# logic 
# 1234 % 10 and 1234 // 10 => 4 and 123 ( repeat until last number)
# 4 * 10 + 3 = 43
# 43 * 10 + 2 = 432
# 432 * 10 + 1 = 4321
# 1234 != 4321 



n = 1234

num = n



def is_palindrome(num):
    original = num
    result = 0

    while num > 0:
        digit = num % 10
        result = (result * 10) + digit
        num = num // 10

    print(result)

    return original == result

print(is_palindrome(num))



# TC = O(log10(N))
# SC = O(1)