#10. Write a program to check if person is eligible to marry or not (male age >=21 and

gender = input("Enter gender (male/female): ")
age = int(input("Enter your age: "))

if gender == "male" and age >= 21:
    print("Boy is eli for marriage.")

elif gender == "female" and age >= 18:
    print("Eligible to marry")

else:
    print("Pehle padhai karlo.")

