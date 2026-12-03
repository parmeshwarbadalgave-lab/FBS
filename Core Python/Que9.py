#9. Input 5 subject marks from user and display grade(eg.First class,Second class ..)

m1 = int(input("Enter 1st marks: "))
m2 = int(input("Enter 2nd marks: "))
m3 = int(input("Enter 3rd marks: "))
m4 = int(input("Enter 4th marks: "))
m5 = int(input("Enter 5th marks: "))

total = m1 + m2 + m3 + m4 + m5

per = total / 5

if per >= 75:
    print("Distinction")
elif per >= 60:
    print("First Class")
elif per >= 50:
    print("Second Class")
elif per >= 35:
    print("Pass Class")
else:
    print("Fail")