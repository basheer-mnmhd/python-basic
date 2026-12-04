
# Creating a Dictionary
dict = {"name": "John", "age": 30, "city": "New York"}
print(dict)

# Accessing with Brackets: Using get

my_dict = {"name": "John", "age": 30}
print(my_dict["name"]) 
print(my_dict.get("age"))
print(my_dict.get("salary"))

# Changing Dictionary Items

my_dict = {"name": "John", "age": 30}
my_dict["age"] = 31
print(my_dict)

# Adding Items to a Dictionary

my_dict["city"] = "New York"
print(my_dict) 


my_dict = {"name": "John", "age": 30, "city": "New York"}
age = my_dict.pop("age")
print(age) 
print(my_dict)


my_dict = {"name": "John", "age": 30}
last_item = my_dict.popitem()
print(last_item) 


my_dict = {"name": "John", "age": 30}
del my_dict["age"]
print(my_dict) 


my_dict.clear()
print(my_dict)

# Copying a Dictionary
original = {"name": "John", "age": 30}
copy_dict = original.copy()
print(copy_dict)


original = {"name": "John", "age": 30}
copy_dict = dict(original)
print(copy_dict) 


# Nested Dictionaries

ct = {
 "person1": {"name": "John", "age": 30},
 "person2": {"name": "Alice", "age": 25}
}
print(ct["person1"]["name"])


# Dictionary Methods

my_dict = {"name": "John", "age": 30}
print(my_dict.keys())

print(my_dict.values()) 
print(my_dict.items())


my_dict = {"name": "John", "age": 30}
my_dict.update({"city": "New York", "age": 31})
print(my_dict)


keys = ["name", "age", "city"]
new_dict = dict.fromkeys(keys, "Unknown")
print(new_dict) 

#  setdefault(key, value)
my_dict = {"name": "John", "age": 30}
city = my_dict.setdefault("city", "New York")
print(city) 
print(my_dict) 




