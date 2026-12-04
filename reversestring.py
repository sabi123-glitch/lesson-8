string = input("Please enter your own string")

string2=('')
for i in string:
    string2 = i + string2

print("the original sentence is", string)
print("the reverse sentence is", string2)

