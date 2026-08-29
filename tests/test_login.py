import allure

from data.data_message import ResponseMessage
from data.data_user import LoginData, UserFields
from pages.page_login import LoginPage


@allure.epic("QA Desk API")
@allure.feature("User login")
class TestLogin:

    @allure.title("Can log in as a registered user")
    def test_login_registered_user(self, registered_user):
        login_data = LoginData(email=registered_user.email, password=registered_user.password)
        response = LoginPage.login(login_data.to_dict())
        assert response.status_code == 201
        assert response.json()["user"]["email"] == registered_user.email
        assert "id" in response.json()["user"]
        assert "access_token" in response.json()["token"]

    @allure.title("Cannot log in with a wrong password")
    def test_login_registered_user_with_wrong_password(self, registered_user):
        login_data = LoginData(email=registered_user.email, password=UserFields.WRONG_PASSWORD)
        response = LoginPage.login(login_data.to_dict())
        assert response.status_code == 404
        assert response.json() == {
            "statusCode": 404,
            "message": ResponseMessage.WRONG_CREDENTIALS,
        }
