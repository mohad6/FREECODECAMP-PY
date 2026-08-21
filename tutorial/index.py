
# # nameing of variable and use of string and print function in python
# user_name = "mohad"
# print(user_name)
# user_age = 20  
# print(user_age)

# # lorem_ipsum = "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
# # text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit."

# print('My favorite colors are', 'black', 'green', 'red')
# print('My favorite colors are, blue, green, red')
# print('My favorite colors are blue green "red"')
# # dictionary
# my_dict ={"name": "mohad",
#           "age": 20, 
#           "city": "New York",
#           "country": "usa"
#           }
# print(type(my_dict))
# var = {7, "hello", "3", 4.0}
# print(type(var))
# var1 =(7, "hello", "3", 4.0)
# print(type(var1))

# account_balance = 12
# print(isinstance(account_balance, (str, int)))
# name = "mohad"
# # print(isinstance(name, str))
# name = 12
# print(isinstance(name, str))

my_str1 = "where are you"
print("you" in my_str1)
print("location" in my_str1)
print(len(my_str1))
print(my_str1[0])
print(my_str1[-2])
var1 = "mo"
var2="had"
var_plus = var1 + var2
print(var_plus.upper())
car = "beep"
car_sound = car * 3
print(car_sound)

my_str = 'Hello world'
print(my_str[0:4]) 
course = "mathematics"
print(course[:4])
print(course[5:8])
print (course[::-1])
print(f'My name is {var_plus} and I am learning {course}')