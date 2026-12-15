# count = 0

# def minecraft(emoji):
#     def decorator(func):
#         global count
#         count += 1

#         def wrapper(*args):
#             return f'{emoji} {func(*args)}'
#         return wrapper
#     return decorator

# @minecraft('⛏️')
# def mine(block):
#     return f'You mined {block}'

# @minecraft('🔨')
# def craft(item, amount):
#     return f'You crafted {amount} {item}'

# @minecraft('💥')
# def spawn():
#     return 'Creeper appeared!'

# print(mine("Diamond"))
# print(craft("Torch", 40))
# print(spawn())

# print(f"Decorates Used: {count}")


#--------------------------------------------------------

# user_permissions = ["Admin"]

# def check_permission(permission):
#     def decorator(func):
#         def wrapper(*args, **kwargs):
#             if permission not in user_permissions:
#                 raise PermissionError(
#                     f"The user does not have sufficient permissions "
#                     f"to execute the {func.__name__} function.")
#             func(*args, **kwargs)
#         wrapper.__name__ = func.__name__
#         return wrapper
#     return decorator


# @check_permission("Admin")
# def delete_site():
#     print("Deleting the site")

# @check_permission("User_1")
# def add_comment():
#     print("Adding a comment")

# delete_site()
# try:
#     add_comment()
# except PermissionError as error:
#     print(f"PermissionError: {error}")

#------------------------------------------


navigate = {}

def callback(path):
    def decorator(func):
        navigate[path] = func
    return decorator

@callback('//')
def example():
    print("Example of a function that returns a server response")
    return "Ok"

route = navigate.get('//')
if route:
    response = route()
    print("Response:", response)
else:
    print("There's no such a path")
