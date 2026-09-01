import requests
from data.data_url import Url


class LoginApi:
    @staticmethod
    def login(login_data: dict):
        return requests.post(Url.LOGIN_URL, json=login_data)
