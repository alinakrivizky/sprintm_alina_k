from api.login_api import LoginApi
from api.registration_api import RegistrationApi
from data.data_user import LoginData
from helpers.new_user_data_generate import GenerateUserData


class UserHelper:
    @staticmethod
    def get_access_token(user_data):
        login_data = LoginData(email=user_data.email, password=user_data.password)
        return LoginApi.login(login_data.to_dict()).json()["token"]["access_token"]

    @classmethod
    def create_user_and_get_token(cls):
        user_data = GenerateUserData.generate_register_data()
        RegistrationApi.register(user_data.to_dict())
        return cls.get_access_token(user_data)
