import allure
import pytest

from api.listing_api import ListingApi
from data.data_listing import ListingFields
from data.data_message import ResponseMessage
from helpers.new_listing_data_generate import GenerateListingData


@allure.epic("QA Desk API")
@allure.feature("Listing update")
class TestEditListing:

    @pytest.mark.parametrize("field, new_value", [
        ("name", ListingFields.UPDATED_NAME),
        ("price", str(ListingFields.UPDATED_PRICE)),
        ("description", ListingFields.UPDATED_DESCRIPTION),
        ("city", ListingFields.UPDATED_CITY),
        ("condition", ListingFields.CONDITION_USED),
    ])
    @allure.title("Can edit a field of an own listing")
    def test_edit_field_of_own_listing(
        self, access_token, created_listing_id, field, new_value
    ):
        updated_listing_data = GenerateListingData.generate_listing_data().to_dict()
        updated_listing_data[field] = new_value
        response = ListingApi.update_listing(created_listing_id, updated_listing_data, access_token)
        assert response.status_code == 200
        assert response.json()["id"] == created_listing_id
        assert str(response.json()[field]) == new_value

    @allure.title("Cannot edit a listing created by another user")
    def test_edit_listing_created_by_another_user(
        self, another_user_access_token, created_listing_id
    ):
        updated_listing_data = GenerateListingData.generate_listing_data().to_dict()
        updated_listing_data["name"] = ListingFields.UPDATED_NAME
        response = ListingApi.update_listing(
            created_listing_id, updated_listing_data, another_user_access_token
        )
        assert response.status_code == 401
        assert response.json() == {
            "message": ResponseMessage.NO_EDIT_RIGHTS,
            "error": "Unauthorized",
            "statusCode": 401,
        }
