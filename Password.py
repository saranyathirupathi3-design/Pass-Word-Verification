# Class for Password Validation
class PasswordValidator:
    def __init__(self, password):
        self.password = password

    def validate(self):
        if len(self.password) < 8:
            print("Password is invalid: Less than 8 characters")
            return False

        has_upper = any(char.isupper() for char in self.password)
        has_special = any(not char.isalnum() for char in self.password)

        if not has_upper:
            print("Password is invalid: Must contain at least one uppercase letter")
        if not has_special:
            print("Password is invalid: Must contain at least one special character")

        if has_upper and has_special:
            print("Password is valid")
            return True
        return False

# Main program for password only
if __name__ == "__main__":
    password_input = input("Enter Password: ")
    password_validator = PasswordValidator(password_input)
    password_validator.validate()
