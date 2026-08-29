import requests

from data.data_url import Url


class RegistrationPage:
    @staticmethod
    def register(register_data: dict):
        return requests.post(Url.REGISTER_URL, json=register_data)
