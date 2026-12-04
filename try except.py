#a=10
#b=0
#try:
#    print(a/b)
#except ZeroDivisionError:
#    print("you can't divide by zero!")

#try:
#    num=int(input("enter a number:"))
#    result=10/num
#except ZeroDivisionError:
#    print("division by zero is not allowed!")
#else:
#    print(f"the result is {result}")
#finally:
#    print("this will always be printed.")

#x=-5
#if x<0:
#    raise ValueError("negative numbers are not allowed!")

#class NegativeNumberError(Exception):
#    pass

#def check_number(num):
#    if num<0:
#        raise NegativeNumberError("negative numbers are not allowed!")
#    try:
#        check_number(-10)
#    except NegativeNumberError as e:
#        print(e)
