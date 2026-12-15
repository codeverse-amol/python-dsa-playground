## DSA
# Extraction of digits - concept solves:

# - count digits
# - reverse a number
# - check palindrome
# - armstrong number


# Extraction of digits solves the problem like above. The concept is to extract the digits of a number using the modulus operator and integer division.

# given n = 5873

# 5873 % 10 = 3
# 5873 // 10 = 587
# 587 % 10 = 7
# 587 // 10 = 58
# 58 % 10 = 8
# 58 // 10 = 5
# 5 % 10 = 5
# 5 // 10 = 0


# if we convert this into code, it will look like this:


n = 5873

while n > 0:

    last_digit = n % 10

    print(last_digit)

    n = n // 10

    