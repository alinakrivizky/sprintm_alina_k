import allure

from data.data_message import ResponseMessage
from pages.page_registration import RegistrationPage


@allure.epic("QA Desk API")
@allure.feature("User registration")
class TestRegistration:

    @allure.title("Can register a user with a unique email")
    def test_register_user_with_unique_email(self, new_user_data):
        response = RegistrationPage.register(new_user_data.to_dict())
        assert response.status_code == 201
        assert response.json()["user"]["email"] == new_user_data.email
        assert "id" in response.json()["user"]
        assert "access_token" in response.json()["access_token"]

    @allure.title("Cannot register a user with an already used email")
    def test_register_user_with_already_used_email(self, registered_user):
        response = RegistrationPage.register(registered_user.to_dict())
        assert response.status_code == 400
        assert response.json() == {
            "statusCode": 400,
            "message": ResponseMessage.EMAIL_ALREADY_USED,
        }
