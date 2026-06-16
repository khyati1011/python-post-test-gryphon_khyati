class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass
try:
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    marks = float(input("enter marks:"))
    if age< 15 or age> 30:
        raise InvalidAgeError("invalid age!")
    if marks<0 or marks>100:
        raise InvalidMarksError("invalid marks!")
    print("student regidters succesfully!")
except InvalidAgeError as e:
    print(e)
except InvalidMarksError as e:      
    print(e)
finally:
    print("registration process completed!")