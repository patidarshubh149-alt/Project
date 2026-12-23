import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "@#$%&*!"

all_characters = letters + numbers + symbols

length = int(input("How many Characters of password."))

password = ""

for i in range(length):
    password = password + random.choice(all_characters)
print("Your Password is: ", password)