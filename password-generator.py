# password Genrator

import random

symbols_lenght = int(input("enter a number of symbols:"))
digits_lenght = int(input("enter a number of digites:"))
letters_lenght = int(input("enter a number of letters:"))


symbols = ['!','@','#','$','&','*']
digits = [1,2,3,4,5,6,7,8,9,0]
letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']


password_list = []

# getting random symbol
for i in range(0,symbols_lenght):
    password_list.append(random.choice(symbols))
    
# Getting random digits
for i in range(0,digits_lenght):
    password_list.append(random.choice(digits))
    
# Getting random letters
for i in range(0,letters_lenght):
    password_list.append(random.choice(letters))
    
# print password list

random.shuffle(password_list)
password = ''

# convert list to string

for char in password_list:
    password =  password + str(char)
print(f"your password is {password}")