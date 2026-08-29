import requests

try:
    from requests_toolbelt.multipart.encoder import MultipartEncoder
except ImportError:  # pragma: no cover - fallback for environments without requests-toolbelt
    class MultipartEncoder:
        def __init__(self, fields: dict):
            self.fields = fields
            self.content_type = "application/x-www-form-urlencoded"

from data.data_url import Url


class ListingPage:
    @staticmethod
    def multipart_headers(body: MultipartEncoder, access_token: str = ""):
        return {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": body.content_type,
        }

    @staticmethod
    def json_headers(access_token: str = ""):
        return {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
        }

    @classmethod
    def create_listing(cls, listing_data: dict, access_token: str = ""):
        body = MultipartEncoder(fields=listing_data)
        return requests.post(
            Url.CREATE_LISTING_URL,
            data=body,
            headers=cls.multipart_headers(body, access_token),
        )

    @classmethod
    def update_listing(cls, listing_id: int, listing_data: dict, access_token: str = ""):
        body = MultipartEncoder(fields=listing_data)
        return requests.patch(
            f"{Url.UPDATE_LISTING_URL}/{listing_id}",
            data=body,
            headers=cls.multipart_headers(body, access_token),
        )

    @classmethod
    def delete_listing(cls, listing_id: int, access_token: str = ""):
        return requests.delete(
            f"{Url.LISTINGS_URL}/{listing_id}",
            headers=cls.json_headers(access_token),
        )

    @classmethod
    def get_own_listings(cls, access_token: str = "", page: int = 1):
        return requests.get(
            f"{Url.OWN_LISTINGS_URL}/{page}",
            headers=cls.json_headers(access_token),
        )
