#function defenition

# def greet():
#     print("hello world")

# #FUNCTION CALL
# greet()

# def greet(name,age):
#     print(f"welcome{name} your age is {age}")
#     greet("basheer",21)

# def greet(name,age,place):
#     print(f"welcome{name} your age is {age}and your from {place}")
#     greet("jhon",25,"mlp")

#     greet(age=28,place="mlp",name="jhon")

# def greet(name,age,place="no place"):
#     print(f"welcome{name} your age is {age}and your from {place}")
#     greet("jhon",25)
#     greet("jhon",25,"pkd")
#     greet("basheer",25,"mlp")

# def add(a,b):
#     '''this adds two numbers'''
#     print(a+b)


# add(10,20)

# print(add.__doc__)


# def multiply(a,b):
#     print(a*b)

# result=multiply(4,5)
# print(result)


# def multiply(a,b):
#     return a*b

# result=multiply(4,5)
# print(result)


# numbers=[1,2,3,4,5,6,7,8,9,10]
# squared=map(lambda x:x**2,numbers)
# print(list(squared))


# numbers=[1,2,3,4,5,6,7,8,9,10]
# filterd_data =filter(lambda x:x%2==0,numbers)
# print(list(filterd_data ))




# from functools import reduce
# numbers=[1,2,3,4,5,6,7,8,9,10]
# sum_result =reduce(lambda x,y:x+y,numbers,0)
# print(sum_result )

# def largest (a,b,c,d,e):
#     return max(a,b,c,d,e)
# result=largest(1,2,3,4,5)
# print("largest value:",result)

# def increment(n):
#  return lambda x: x + n

# add = increment(5)
# print(add(10))



# x = 10 
# def outer_function():
#  x = 5
#  def inner_function():
#   x = 2 
#  print(x)

#  inner_function()
# outer_function() 
# print(x) 

# count=20
# def num():
#   global count
#   count=count+5
#   print(count)

# num()


# def abcd(*a):
#   print(a)

# abcd(1,2,3,4,5,6,7,8,9,10)


# def abcd(*a):
#   sum=0
#   for i in a:
#     sum+=i
#     return sum

# print(abcd(1,2,3,4,5,6,7,8,9,10))

# def details(**n):
#     print(n)
#     print(n.items())
#     for i,j in n.items():
#       print(i,j)

# details(name="bashii",age="21",place="mlp",state="kerala")

# def details(a,*args,**kwargs):
#     print(a)
#     print(args)
#     print(kwargs)

# details(1,2,3,4,5,6,7,8,9,10,name="bashii",age="21",place="mlp",state="kerala")

# def even():
#     for i in range(1,11):
#         if i%2==0:
#             print(i)
# even()


def abcd(n):
    odd_sum=0
    even_sum=0
    for i in range(1,n+1):
        if i%2==0:
            even_sum+=i

    else:
        odd_sum+=i
    print("odd sum=",odd_sum)
    print("even sum=",even_sum)
abcd(20)






