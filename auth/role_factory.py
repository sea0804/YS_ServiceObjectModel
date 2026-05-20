from auth.token_provider import TokenProvider
from config.headers import Headers
from services.users.api import UsersAPI
from services.wishlists.api import WishlistsAPI


class ServiceContainer:
    def __init__(self):
        self.users_api: UsersAPI = None
        self.wishlists_api: WishlistsAPI = None



class MultiRoleServiceFactory:
    def __init__(self):
        self._cache = {}

    def _get_headers_for_role(self, role:str):
        headers = Headers()

        if role = "admin":
            headers.basic = headers.basic
        elif role = "manager":
            token = TokenProvider().get_token_for_role("manager")
            headers_basic = {
                "X-API-KEY":f"{token}",
                "X-manager-role": "manager"
            }
        elif role = "public":
            token = TokenProvider()._get_public_token("public")
            headers_basic = {
                "X-PUBLIC-KEY": f"{token}",
                "X-public-role": "public"
            }

        return headers

    def get_services(self, role:str) -> ServiceContainer:
        if role in self._cache:
            return self._cache[role]

        headers = self._get_headers_for_role(role)
        services_apis = {
            "users_api": UsersAPI(),
            "wishlist_api": WishlistsAPI()
        }
        for api in services_apis.values():
            api.headers = headers

        services = ServiceContainer()
        for name, api in services_apis.items():
            setattr(services, name, api)
            # Здесь идет переопределение имени и апи для каждого сервиса в сервис контейнере:
            # перебираются объекты из services_apis и в объект класса ServicesContainer
            # установятся новые аттрибуты по "имя"\"ключ" (users_api: UsersAPI())
            # изначально в ините мы прописали сервисы для автодополнений и установили их значение None
            self._cache[role] = services
            return services