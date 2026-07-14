"""
42. WAP to create a password authentication system.
Allow the user 3 attempts to enter the password.
"""

password = "python123"

attempt = 1

while attempt <= 3:

    user = input("Enter Password: ")

    if user == password:
        print("Access Granted")
        break
    else:
        print("Wrong Password")
        attempt = attempt + 1

if attempt == 4:
    print("Access Denied")