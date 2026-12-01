#to reduce lines of code
#execute the task multiple no.of times with different inputs

#sytax:
#map(function itereable)

data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

res = list(map(lambda num: num ** 2, data))

print(res)
 