#test login API
#rules
#1.username cannot be empty.
#2.password cannot be empty.
#3.username must be admin.
#4.password must be admin@123

class emptyUsernameError(Exception):
    pass
class emptyPasswordError(Exception):
    pass
class invalidCredentialsError(Exception):
    pass
def login(username,password):
    if not username :
        raise emptyUsernameError("Username  cannot be empty")
    if not password:
        raise emptyPasswordError("password cannot be empty")
    if username!="admin" or password!="admin@123":
        raise invalidCredentialsError("Invalid credentials.")
    print("valid credintials")
    try:
        login("admin","admin@123")
    except emptyUsernameError as e:
        print(e)
    except emptyPasswordError as e :
        print(e)
    except invalidCredentialsError as e:
        print(e)
    finally:
        print("login test successfully!")