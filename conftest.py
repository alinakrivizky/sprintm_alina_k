import pytest

from helpers.new_listing_data_generate import GenerateListingData
from helpers.new_user_data_generate import GenerateUserData
from helpers.registered_user_create import UserHelper
from pages.page_listing import ListingPage
from pages.page_registration import RegistrationPage


@pytest.fixture
def new_user_data():
    return GenerateUserData.generate_register_data()


@pytest.fixture
def registered_user(new_user_data):
    RegistrationPage.register(new_user_data.to_dict())
    return new_user_data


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
        ListingPage.delete_listing(listing_id, access_token)


@pytest.fixture
def new_listing_data():
    return GenerateListingData.generate_listing_data()


@pytest.fixture
def created_listing_id(access_token, new_listing_data, listing_cleanup):
    response = ListingPage.create_listing(new_listing_data.to_dict(), access_token)
    listing_id = response.json()["id"]
    listing_cleanup.append(listing_id)
    return listing_id
