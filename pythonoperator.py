#arithmetic operators
# x=12
# y=5
# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y)
# print(x%y)
# print(x//y)
# print(x**y)

#assignment operator
# a=10
# a=20
# print(a)
# a+=10
# print(a)
# a-=5
# print(a)
# a*=2
# print(a)
# a/=2
# print(a)
# a//=2
# print(a)
# a**=2
# print(a)
# a%=2

# print(a)

#comparison operators

# a=10
# b=10
# print(a==b)
# print(a!=b)
# print(a>b)
# print(a<b)
# print(a>=b)
# print(a<=b)

#logical operators

# a=False
# b=False
# print(a and b)
# print(a or b)
# print(not(a))

#membership operators
# a=["a","b","c"]
# print("a" in "c")
# print("z" not in a)
#identity operators
# a=[1,2,3,]
# b=[1,2,3,]
# print(a==b)
# print(a is b)

# a="welcome, my, world"
# print(a[0:7])
# print(a[-5:])
# print(a[0:17:2])
# print(a[::-1])

# s="kerala state"
# newb=s.replace("state","malappuram")
# print(newb)


# s="hello"
# a="world"
# result=s+","+a+"_"
# print(result)

# s="kerala","a","state"
# sentence=" ".join(s)
# print(sentence)

# print("my \nworld")
# print("my \tworld")
# print("my \'world\'")
# print("my \"world\"")
# print("my \\world")

# s="my world"
# print(len(s))

# s="my world"
# print(s.strip())

# s="my world"
# print(s.split(","))

# s="my world"
# print(s.find("my"))

# s="my world"
# print(s.count("world"))

# print(s.startswith("my"))
# print(s.endswith("world"))

# s="my world"
# print(s.upper())
# print(s.lower())

# s="world"
# print(s.upper())

# s="PYTHON"
# print(s.lower())

# a="hello, world"
# new=a.replace("world","python")
# print(new)

# s="hell0"
# print(s[1:4])

# s="python"
# print(s[::-1])


# a="hello","world"
# sent=" ".join(a)
# print(sent)

# s="hi"


# s="concatenate"
# print("cat" in s)


# s="banana"
# print(s.count("a"))


# s="hello,world"
# print(s.strip())

# s ="hello"
# print(s.index("o"))

# s="a,b,c,d"
# print(s.split(","))

# s="a","b","c"
# print("".join(s))

# s="abcdef"
# print(s[::2])

# s="banana"
# print(s.replace("a","o"))

# s="hello123"
# print(s.isalnum)


list


mylist=[1,2,3,4,"python",5.6]
print(mylist)


my_list = ['apple', 'banana', 'cherry']
print(my_list[1])
print(my_list[-2]) 

my_list = ['apple', 'banana', 'cherry']
my_list[2] = 'orange'
print(my_list)

my_list = ['apple', 'banana']
my_list.append('cherry')
print(my_list)

my_list = ['apple', 'banana']
my_list.insert(1, 'cherry')
print(my_list)


my_list = ['apple', 'banana']
new_list = ['cherry', 'orange']
my_list.extend(new_list)
print(my_list)

my_list = ['apple', 'banana', 'cherry']
my_list.remove('banana')
print(my_list)

my_list = ['apple', 'banana', 'cherry']
popped_item = my_list.pop(0)
print(popped_item) 
print(my_list) 

my_list = ['apple', 'banana', 'cherry']
del my_list[2]
print(my_list)


my_list = ['apple', 'banana', 'cherry']
my_list.clear()
print(my_list)

my_list = [1, 2, 3, 2, 4]
print(my_list.count(2))

my_list = ['apple', 'banana', 'cherry']
print(my_list.index('apple')) 

my_list = [1, 2, 3]
my_list.reverse()
print(my_list) 

my_list = [3, 1, 2]
my_list.sort()
print(my_list) 

original_list = [1, 2, 3]
copied_list = original_list.copy()
print(copied_list) 

numbers = [3, 5, 1, 4, 2]
numbers.sort()
print(numbers) 
numbers.sort(reverse=True) 
print(numbers) 

original = [3, 1, 4]
sorted_list = sorted(original)
print(sorted_list) 

original_list = ['apple', 'banana', 'cherry']
copied_list = original_list.copy()
copied_list = original_list[:]

list1 = ['apple', 'banana']
list2 = ['cherry', 'orange']
combined_list = list1 + list2
print(combined_list)

list1 = ['apple', 'banana']
list2 = ['cherry', 'orange']
list1.extend(list2)
print(list1) 




