import os
from dotenv import load_dotenv

load_dotenv()


class TokenProvider:

    def get_token_for_role(self, role:str):
        if role == "admin":
            return self._get_admin_token()
        elif role == "manager":
            return self._get_manager_token()

    # здесь описывается как мы токен получаем. это может юыть как статический, так и динамический
    def _get_admin_token(self):
        token = os.getenv("API_TOKEN")
        print(token)
        return token

    # здесь описывается как мы токен получаем. это может юыть как статический, так и динамический
    def _get_manager_token(self):
        token = "MANAGER_TOKEN: TYRTDSEYXDHcfjvgkhblkjnefwsdbavgjhd123"
        print(token)
        return token

    def _get_public_token(self):
        token = "PUBLIC_TOKEN: #$@%QWS%^$^Rf6gqad87gq"
        print(token)
        return token


TokenProvider().get_token_for_role("admin") #ПОлучим админский токен, если вписть манагер - будет манагерский