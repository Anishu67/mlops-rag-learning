# # city = "Mumbai"
# # country = "India"
# # year = 2025

# # print(f"I live in {city}, {country} in {year}")

# # a = 23
# # b = 21

# # sum = a + b
# # difference = a - b
# # multi = a*b

# # print(f"sum is {sum}""\n"f"difference is {difference}""\n"f"multiplication is {multi}")

# # def add_numbers(a,b):
# #     return a+b

# # add = add_numbers(7,8)
# # print(add)

# # def greet(name,age):
# #     return f"hello {name}, your age is {age} years old"

# # Greet = greet("Shubham",23)
# # print(Greet)

# # def login_check(password):
# #     if password == "admin123":
# #         return "login succesfull"
# #     else:
# #         return "Invalid password"
    
# # print(login_check("admin123"))
# # print(login_check("wrongpass"))

# # def access_token(token):
# #     if token:
# #         return "access granted"
# #     else:
# #         return "Unauthorized"
    
# # print(access_token("askken"))
# # print(access_token(None))

# # services = ['Frontend','Backend','rag','database']
# # for service in services:

# #     print("Service running",service)
    
# # print(f"{len(services)} services are present in list")

# # user = {
# #     "name" : "Shubham",
# #     "logged_in" : False
# # }

# # if user["logged_in"] == True:
# #     print("Welcome Shubham")

# # else :
# #     print("bye")

# # def api_response(message,status):
# #     return {
# #         "message": message,
# #         "status" : status
# #     }
# # response = api_response("succeed",200)
# # print(response)

# # models = ["gpt-4", "llama", "mistral"]

# # for model in models:
# #     if "a" in model:
# #         print(model)

# # def process_request(is_authenticated,query):
# #     if not is_authenticated:
# #          return {"error": "Unauthorized"}
# #     else:
# #         return {"answer": f"You asked: {query}"}
    
# # print(process_request(False, "What is ML?"))
# # print(process_request(True, "What is ML?"))

# # def authenticate(username,password):
# #     if username == "admin" and password == "secret":
# #         return "Authentication successful"

# #     else:
# #         return "Authentication failed"

# # creds = authenticate("admin","secret") 
# # print(creds)
    

# # def validate_token(token):
# #     if not token or token.strip()=="":
# #         return "Token Missing"
    
# #     else:
# #         return "Token valid"
    
# # print(validate_token(" "))

# # def rate_limit(request_count):
# #     if request_count >= 100:
# #         return "Too many requests"
# #     else:
# #         return "Request allowed"
    
# # print(rate_limit(12))

# # def model_status(model_name):
# #     return "Model available" if model_name == "gpt-4"  else "Model not available" 

# # print(model_status("gpt-4"))

# # services = ["frontend", "backend", "rag", "database"]
# # statuses = [True, False, True, True]
# # for status , service in zip(statuses,services):
# #         if status:
                
                
# #                 print(service)

# # models = ["gpt-4", "llama", "bert", "mistral"]

# # for model in models:
# #     if "a" in model:
# #         print(model)

# # user = {
# #   "username": "shubham",
# #   "role": "student",
# #   "active": True
# # }

# # if user["active"] == True:
# #     print(f"Welcome",user["username"])

# # def build_response(message,response):
# #     return {
# #         "message":message,
# #         "response":response
# #     }

# # print(build_response("success",200))

# # def add_monitoring(services):
# #     return services + ["monitoring"]

# # services = ["frontend", "backend", "rag", "database"]

# # updated_services = add_monitoring(services)

# # print(updated_services)

# # def login_api(username,password):
# #     if username == "abc" and password == 123:
# #         return {

# #             "token": "abc123",
# #             "status": 200
# #         }
# #     else:
# #         return {

# #             "error": "Invalid credentials",
# #             "status": 401
# #         }
    
# # print(login_api("abc",123))
# # print(login_api("Shubham",231))

# # def rag_query(is_authenticated,question):
# #     if not is_authenticated:
# #         return {"error": "Unauthorized"}
# #     else:
# #         return {"answer": f"You asked: {question}"}
    
# # print(rag_query(False,"When we will finish"))
# # print(rag_query(True,"When we will finish"))

# services = {
#   "frontend": True,
#   "backend": True,
#   "rag": False
# }

# for service,status in services.items():
#     if status:
#         print(f"{service} is running")

#     else:
#         print(f"{service} id down")