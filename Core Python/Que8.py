#8. Write a program to prompt user to enter userid and password. after verifying userid and password display a 4 digti random number and ask user to enter the same. If user enters the same number then show him success message otherwise failed.(Something like captcha)

import random

userid = input("Enter User ID: ")
password = input("Enter Password: ")

if userid == "admin" and password == "1234":

    num = random.randint(1000, 9999)

    print("Your CAPTCHA number is:", num)

    captcha = int(input("Enter the same number: "))

    if captcha == num:
        print("Login Success")
    else:
        print("Login Failed")

else:
    print("Invalid User ID or Password")
