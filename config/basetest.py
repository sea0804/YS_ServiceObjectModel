import pytest

from services.users.api import UsersAPI
from services.wishlists.api import WishlistsAPI


class BaseTest:

    # def setup_method(self):
    #     self.users_api = UsersAPI()
    #     self.wishlists_api = WishlistsAPI()

    _service_by_role = None

    @property
    def admin(self):
        return self._service_by_role("admin")

    @property
    def manager(self):
        return self._service_by_role("manager")

    @property
    def public(self):
        return self._service_by_role("public") # если добавился новый тип пользователя, нужно прописать в токен провайдере логику получения токена и в роле фактори обозначить хэдеры


    @pytest.fixture(autouse=True)
    def _inject_services(self, get_service_by_role):
        self._service_by_role = get_service_by_role