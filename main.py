myData = [] # We make an empty list

for n in range(5):
    x = int(input("Give me an integer: "))
    myData.append(x)

print("Data inputted", myData)
print("Average: ", sum(myData)/5)
