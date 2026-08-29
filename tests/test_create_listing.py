import allure
import pytest

from data.data_listing import ListingFields
from data.data_message import ResponseMessage
from helpers.new_listing_data_generate import GenerateListingData
from pages.page_listing import ListingPage


@allure.epic("QA Desk API")
@allure.feature("Listing creation")
class TestCreateListing:

    @pytest.mark.parametrize("category", ListingFields.CATEGORIES)
    @allure.title("Can create a listing in any category")
    def test_create_listing_in_category(self, access_token, listing_cleanup, category):
        listing_data = GenerateListingData.generate_listing_data(category=category)
        response = ListingPage.create_listing(listing_data.to_dict(), access_token)
        listing_cleanup.append(response.json()["id"])
        assert response.status_code == 201
        assert response.json()["name"] == listing_data.name
        assert response.json()["category"] == category
        assert response.json()["condition"] == listing_data.condition
        assert response.json()["city"] == listing_data.city
        assert response.json()["description"] == listing_data.description
        assert response.json()["price"] == listing_data.price

    @allure.title("Cannot create a listing without authorization")
    def test_create_listing_without_authorization(self, new_listing_data):
        response = ListingPage.create_listing(new_listing_data.to_dict())
        assert response.status_code == 401
        assert response.json() == {"messege": ResponseMessage.INVALID_TOKEN}
