def sum(num1, num2):
    return num1 + num2
total = sum(2,3)
print(total)

def sum(num1=0, num2=0):
    if(type(num1)is not int or type(num2) is not int):
         return 0
    return num1 + num2

total = sum(1,2)
print(total)


def multiple_item(*args):
    print(args)
    print(type(args))

multiple_item("Dave","John","Sara")

def mult_named_items(**kwargs):
    print(kwargs)
    print(type(kwargs))

mult_named_items(first = "Dave",last = "Sara")



