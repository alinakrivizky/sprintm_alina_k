import pytest

from api.listing_api import ListingApi
from api.registration_api import RegistrationApi
from helpers.new_listing_data_generate import GenerateListingData
from helpers.new_user_data_generate import GenerateUserData
from helpers.registered_user_create import UserHelper


@pytest.fixture
def registered_user():
    user_data = GenerateUserData.generate_register_data()
    RegistrationApi.register(user_data.to_dict())
    return user_data


@pytest.fixture
def access_token(registered_user):
    return UserHelper.get_access_token(registered_user)


@pytest.fixture
def another_user_access_token():
    return UserHelper.create_user_and_get_token()


@pytest.fixture
def listing_cleanup(access_token):
    listing_ids = []

    yield listing_ids

    for listing_id in listing_ids:
        ListingApi.delete_listing(listing_id, access_token)


@pytest.fixture
def created_listing_id(access_token, listing_cleanup):
    listing_data = GenerateListingData.generate_listing_data()
    response = ListingApi.create_listing(listing_data.to_dict(), access_token)
    listing_id = response.json()["id"]
    listing_cleanup.append(listing_id)
    return listing_id
