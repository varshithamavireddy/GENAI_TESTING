#Rules:
#Marks should be between between 0-100
#negative marks are invalid.
#Marks greater than hundred are invalid.

#1.create your own class of a exception.
#2.Inherit parent class - Exception

class InvalidMarkError(Exception):
    pass

def validate_marks(marks):
    if marks<0 or marks>100:
        raise InvalidMarkError("marks should be between 1 to 100.")
    print("valid marks!")
try:
    validate_marks(-20)#has exception
except InvalidMarkError as e:
    print("Something went wrong!",e)
#validate_marks(120)
#validate_marks(47)