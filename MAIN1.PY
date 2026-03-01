# def is_palindrome(num):
#     return str(num)==str(num)[::-1]
# num1=121
# num2=123


# print(num1,"is palindrome?",
# is_palindrome(num1))
# print(num2,"is palindrome"?,
# is_palindrome(num2))
      

s="This is the sample string"

vowels="aeiou"
count=0

for char in s:
    if char in vowels:
        count+=1

print("Number of vowels",{count})