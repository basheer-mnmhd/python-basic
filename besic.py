# # variable
# a=10
# print(a)

# #data types
# #numeric
# #1.int
# a=10
# print(type(a))
# #2.float 
# a=10.1
# print(type(a))
# #3.complex
# a=10.4j
# print(type(a))

# #4.string
# a="hello"
# print(type(a))

# #5.bool
# a=True
# print(type(a))

# #6.none
# a=None
# print(type(a))

# #collection
# #1.list
# a=[1,2,3,4,5,"banana"]
# print(type(a))

# #2.tuple 
# a=(1,2,3,4,5,"banana")
# print(type(a))

# #3.set
# a={1,2,3,4,5,"apple"}
# print(type(a))

# #4.dictionary
# a={
#     "name":"john",
#     "age": 22
# }
# print(type(a))

# def abcd(*a):
#   print(a)

#   abcd(1,2,3,4,5,6,7,8,9,10)


# def abcd(*a):
#   sum=0
#   for i in a:
#     sum+=i
#     return sum

#   print(abcd(1,2,3,4,5,6,7,8,9,10))

# def details(**n):
#     print(n)
#     print(n.items())
#     for i,j in n.items():
#       print(i,j)

#       details(name="bashii",age="21",place="mlp",state="kerala")

def details(a,*args,**kwargs):
    print(a)
    print(args)
    print(kwargs)

details(1,2,3,4,5,6,7,8,9,10,name="bashii",age="21",place="mlp",state="kerala")







