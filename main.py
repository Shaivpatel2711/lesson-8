hi = ("helicopters")
for i in hi :
    print (i)
n = int(input("Enter a number whose sum you want to find: "))
sum = 0
for i in range(1, n + 1):
    sum =sum + i
    print("sum =", sum)
    #activity 2
string = input("Enter a string to be reversed: ")
string2 = ('')
for i in string:
    string2 = i + string2
print("THE ORIGINAL STRING IS: ", string)
print("THE REVERSED STRING IS: ", string2)
s = int(input("Enter a number : "))
print("numbers from {0} to {1} are:".format(s,1))
for i in range(s, 0, -2):
    print(i)