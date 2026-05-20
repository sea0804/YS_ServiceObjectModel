import allure
from config.basetest import BaseTest

@allure.epic("Users")
@allure.feature("Wishlists")
class TestUsers(BaseTest):

    @allure.title("Get wishlist")
    def test_create_user(self):
        self.admin.users_api.create_user()

        self.manager.users_api.create_user()
        # user = self.users_api.create_user()
        # self.wishlists_api.get_wishlist_by_uuid(user.uuid)
