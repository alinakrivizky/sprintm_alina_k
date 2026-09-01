class UserFields:
    EMAIL_PREFIX = "qa_desk_user_"
    EMAIL_DOMAIN = "example.com"
    PASSWORD = "Password123!"
    WRONG_PASSWORD = "WrongPassword456!"


class RegisterData:
    def __init__(self, email, password, submit_password):
        self.email = email
        self.password = password
        self.submit_password = submit_password

    def to_dict(self):
        return {
            "email": self.email,
            "password": self.password,
            "submitPassword": self.submit_password,
        }


class LoginData:
    def __init__(self, email, password):
        self.email = email
        self.password = password

    def to_dict(self):
        return {
            "email": self.email,
            "password": self.password,
        }
