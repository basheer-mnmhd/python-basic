#function defenition

# def greet():
#     print("hello world")

# #FUNCTION CALL
# greet()

# def greet(name,age):
#     print(f"welcome{name} your age is {age}")
#     greet("basheer",21)

def greet(name,age,place):
    print(f"welcome{name} your age is {age}and your from {place}")
    greet("jhon",25,"mlp")

    greet(age=28,place="mlp",name="jhon")

def greet(name,age,place="no place"):
    print(f"welcome{name} your age is {age}and your from {place}")
    greet("jhon",25)
    greet("jhon",25,"pkd")
    greet("basheer",25,"mlp")

def add(a,b):
    '''this adds two numbers'''
    print(a+b)


add(10,20)

print(add.__doc__)


def multiply(a,b):
    print(a*b)

result=multiply(4,5)
print(result)


def multiply(a,b):
    return a*b

result=multiply(4,5)
print(result)


numbers=[1,2,3,4,5,6,7,8,9,10]
squared=map(lambda x:x**2,numbers)
print(list(squared))


numbers=[1,2,3,4,5,6,7,8,9,10]
filterd_data =filter(lambda x:x%2==0,numbers)
print(list(filterd_data ))




from functools import reduce
numbers=[1,2,3,4,5,6,7,8,9,10]
sum_result =reduce(lambda x,y:x+y,numbers,0)
print(sum_result )

