import allure

from data.data_message import ResponseMessage
from pages.page_listing import ListingPage


@allure.epic("QA Desk API")
@allure.feature("Listing deletion")
class TestDeleteListing:

    @allure.title("Can delete an own listing")
    def test_delete_own_listing(self, access_token, created_listing_id):
        response = ListingPage.delete_listing(created_listing_id, access_token)
        assert response.status_code == 200
        assert response.json() == {"message": ResponseMessage.LISTING_DELETED}

    @allure.title("A deleted listing is no longer returned among the user's listings")
    def test_deleted_listing_is_not_in_own_listings(self, access_token, created_listing_id):
        ListingPage.delete_listing(created_listing_id, access_token)
        response = ListingPage.get_own_listings(access_token)
        assert response.status_code == 200
        assert response.json()["offers"] == []
        assert response.json()["totalPages"] == 0
