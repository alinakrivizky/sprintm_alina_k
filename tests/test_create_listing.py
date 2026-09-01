import allure
import pytest

from api.listing_api import ListingApi
from data.data_listing import ListingFields
from data.data_message import ResponseMessage
from data.response_models import ListingResponse
from helpers.new_listing_data_generate import GenerateListingData


@allure.epic("QA Desk API")
@allure.feature("Listing creation")
class TestCreateListing:

    @pytest.mark.parametrize("category", ListingFields.CATEGORIES)
    @allure.title("Can create a listing in any category")
    def test_create_listing_in_category(self, access_token, listing_cleanup, category):
        listing_data = GenerateListingData.generate_listing_data(category=category)
        response = ListingApi.create_listing(listing_data.to_dict(), access_token)
        listing_cleanup.append(response.json()["id"])
        assert response.status_code == 201
        created_listing = ListingResponse.model_validate(response.json())
        assert created_listing.listing_fields() == listing_data.listing_fields()

    @allure.title("Cannot create a listing without authorization")
    def test_create_listing_without_authorization(self):
        listing_data = GenerateListingData.generate_listing_data()
        response = ListingApi.create_listing(listing_data.to_dict())
        assert response.status_code == 401
        assert response.json() == {"messege": ResponseMessage.INVALID_TOKEN}
