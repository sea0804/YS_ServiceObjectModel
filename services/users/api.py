import allure
import requests
from services.users.payloads import Payloads
from services.users.endpoints import Endpoints
from config.headers import Headers
from utils.helper import Helper
from services.users.models.model_user import UserResponse
from utils.logger import logger

class UsersAPI(Helper):

    def __int__(self):
        self.payloads = Payloads()
        self.headers = Headers()
        self.endpoints = Endpoints()

    @allure.step("Create user")
    def create_user(self) -> UserResponse:
        logger.info(f"Sending POST request to {self.endpoints.create_user}")
        response = requests.post(
            url=self.endpoints.create_user,
            headers=self.headers.basic,
            json= self.payloads.create_user()
        )
        logger.debug(f"Received response: {response.json()}")
        return self._validate_response(response, UserResponse)

