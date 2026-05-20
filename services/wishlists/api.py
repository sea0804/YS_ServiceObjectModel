import allure
import requests
from services.wishlists.payloads import Payloads
from services.wishlists.endpoints import Endpoints
from config.headers import Headers
from utils.helper import Helper
from services.wishlists.models.model_wishlist import ItemsResponse


class WishlistsAPI(Helper):

    def __int__(self):
        self.payloads = Payloads()
        self.headers = Headers()
        self.endpoints = Endpoints()

    @allure.step("Get wishlist by uuid")
    def get_wishlist_by_uuid(self, uuid) -> List[ItemsResponse]:
        response = requests.get(
            url=self.endpoints.get_wishlist_by_uuid(uuid),
            headers=self.headers.basic
        )
        self._validate_response(response, ItemsResponse)
