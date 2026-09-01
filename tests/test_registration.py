import allure

from api.registration_api import RegistrationApi
from data.data_message import ResponseMessage
from helpers.new_user_data_generate import GenerateUserData


@allure.epic("QA Desk API")
@allure.feature("User registration")
class TestRegistration:

    @allure.title("Can register a user with a unique email")
    def test_register_user_with_unique_email(self):
        user_data = GenerateUserData.generate_register_data()
        response = RegistrationApi.register(user_data.to_dict())
        assert response.status_code == 201
        assert response.json()["user"]["email"] == user_data.email
        assert "id" in response.json()["user"]
        assert "access_token" in response.json()["access_token"]

    @allure.title("Cannot register a user with an already used email")
    def test_register_user_with_already_used_email(self, registered_user):
        response = RegistrationApi.register(registered_user.to_dict())
        assert response.status_code == 400
        assert response.json() == {
            "statusCode": 400,
            "message": ResponseMessage.EMAIL_ALREADY_USED,
        }
