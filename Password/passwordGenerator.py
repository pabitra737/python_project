import random
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!#$%&()*+"
print("Welcome to the password generator!")
n_letters = int(input("How many letters would you like in your password?\n"))
n_symbols = int(input("How many symbols would you like?\n"))
n_numbers = int(input("How many numbers would you like?\n"))
password = ""
for i in range(1, n_letters + 1):
    password += random.choice(letters)
for i in range(1, n_symbols + 1):
    password += random.choice(symbols)
for i in range(1, n_numbers + 1):
    password += random.choice(numbers)
password_list = list(password)
random.shuffle(password_list)
final_password = ""
for char in password_list:
    final_password += char
print(f"Your password is: {final_password}")



# import random
# letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
# numbers = "0123456789"
# symbols = "!#$%&()*+"
# print("Welcome to the password generator!")
# n_letters = int(input("How many letters would you like in your password?\n"))
# n_symbols = int(input("How many symbols would you like?\n"))
# n_numbers = int(input("How many numbers would you like?\n"))
# password = []
# for _ in range(n_letters):
#     password.append(random.choice(letters))
# for _ in range(n_symbols):
#     password.append(random.choice(symbols))
# for _ in range(n_numbers):
#     password.append(random.choice(numbers))
# random.shuffle(password)
# final_password = "".join(password)  #fastest way to combine characters
# print(f"Your password is: {final_password}")
