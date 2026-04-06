def validate_email(email):
    
    if "@" not in email:
        return False

    username, domain = email.split("@")

    if username == "":
        return False

    if "." not in domain:
        return False

    return True


email = input("Enter email: ")

if validate_email(email):
    print("Valid Email")
else:
    print("Invalid Email")