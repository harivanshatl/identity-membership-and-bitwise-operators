mark_1 = int(input("enter your 1st marks"))
mark_2 = int(input("enter your 2nd marks"))
mark_3 = int(input("enter your 3rd marks"))
mark_4 = int(input("enter your 4th marks"))
mark_5 = int(input("enter your 5th marks"))
total = mark_1+mark_2+mark_3+mark_4+mark_5
avg = int(total/5)
valid_range = range (0,101)
if avg not in valid_range:
    print("invalid input")
elif avg in range (91,101):
    print("grade is a+")
elif avg in range(81,91):
    print("grade is a")
elif avg in range (71,81):
    print("grade is b")
elif avg in range(61,71):
    print("grade is c")
elif avg in range (51,61):
    print("grade is d")
elif avg in range(41,51):
    print("grade is e")
else :
    print("grade is F")
