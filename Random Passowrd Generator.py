import random

print("Welcome to Random Password generator")

letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]
num = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
char = ["!", "@", "$", "&", "*", "-"]

pw = ""

total = int(input("How long do you want your password to be? (Choose between 8 - 16) \n"))
if total > 16 or total < 8:
    print("Invalid input. Please try again later!")
    exit()

num_let = int(input("How many letters do you want in your password? \n"))
for i in range(num_let):
    pw += random.choice(letters)

rem = total - num_let
print(f"Number of characters remaining: {rem}")

num_num = int(input("How many numbers do you want in your password? \n"))
if num_num > rem:
    print("Number of characters exceeded the available space. Please try again later.")
    exit()
else:
    for i in range(num_num):
        pw += random.choice(num)

rem = rem - num_num
print(f"Number of characters remaining: {rem}")

num_char = int(input("How many special characters do you want in your password? \n"))
if num_char > rem:
    print("Number of characters exceeded the available space. Please try again later.")
    exit()
else:
    for i in range(num_char):
        pw += random.choice(char)

lpw = list(pw)
random.shuffle(lpw)
rpw = "".join(lpw)

print(f"Your random password is: {rpw}")

# Verification check
print(f"Generated password length: {len(rpw)}")
if len(rpw) == total:
    print("Status: Success! The password length matches your total requested length.")
else:
    print(f"Status: Warning! Length mismatch. Expected {total}, but got {len(rpw)}.")
