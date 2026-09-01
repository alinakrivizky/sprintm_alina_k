import uuid

from data.data_user import RegisterData, UserFields


class GenerateUserData:
    @staticmethod
    def generate_email():
        return f"{UserFields.EMAIL_PREFIX}{uuid.uuid4().hex[:12]}@{UserFields.EMAIL_DOMAIN}"

    @classmethod
    def generate_register_data(cls):
        return RegisterData(
            email=cls.generate_email(),
            password=UserFields.PASSWORD,
            submit_password=UserFields.PASSWORD,
        )
