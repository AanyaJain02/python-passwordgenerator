import random
print("---------------------------------")
print(" Welcome to Password Generator! ")
print("---------------------------------")
password_length = int(input("Enter password length (minimum length is 4): "))
while password_length < 4:
    password_length = int(input("Invalid input. Try again: "))

character_pool = "abcdefghijklmnopqrstuvwxyz"
options = {
    "Include uppercase letters? (y/n): " : "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "Include numbers? (y/n): " : "1234567890",
    "Include symbols? (y/n): " : "!@#$%&?/"
}

for question, chars in options.items():
    ans = input(question)
    while ans not in ("y", "n"):
        ans = input("Invalid. Please enter y or n: ")
    if ans == "y":
        character_pool += chars

password = "". join(random.choice(character_pool) for _ in range(password_length))
print("Generated password is: ", password)