# name = "shubham"
# age = 23

# print(name)
# print(age)

# def grit(name):
#     return f"Hello, {name}"
    
# message = grit("Shubham")
# print(message)


# """If else decision making statements"""

# def check_access(is_logged_in):

#     if is_logged_in:
#         return  "Access granted"
#     else:
#         return "Access denied"
    
# print(check_access(True))
# print(check_access(False))


# name = input("Please enter your name : ")
# age = input("Enter your age :")


# try:
#      age=int(age)
#      print("its a correct type")

# except Exception as e :
#     print("It is not a valid input")

 

# if age > 18 :
#     print(f"{name} is a grown up guy")
# else :
#     print(f"{name} is a underage guy")

#code for list

# models = ['Shubham', 'llma', 'mcmg']
# for model in models:
#     print(model)


#dictonarie

# user = {
#     "username" : "Shubham",
#     "role" : "Student",
#     "Active" : True
# }

# print(user["username"])
# print(user["Active"])

# exercises

# def square(number):
#     return number*number
# Square=square(10)
# print(Square)

def add_monitoring(services):
    return services + ["monitoring"]
services = ["rag","frontend","backend","database"]

updated_service = add_monitoring(services)
print(updated_service)

