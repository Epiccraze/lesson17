letter=input ("Enter a word: ")
for i in letter:
    if i=="a":
        print("a is found")
        break
    else:
        print("a is not found")

num=int (input("Choose any positive number"))
if num%20==0:
    print("twist")
elif num%15==0:
    pass
elif num%5==0:
    print("fizz")
elif num%3==0:
    print("buzz")
else:
    print(num)

number=int (11)
while number>0:
    number=number-1
    if number==5:
        continue
    print(number)