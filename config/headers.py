import os
from dotenv import load_dotenv

load_dotenv()

#  # Если токен постоянно обновляетсяю например каждые 115 минут
# def get_token():
#     # Пишем код для получения токена.
#     token = "123"
#     # Прокидываем токен в переменную для токена в .env
#     os.environ["API_TOKEN"] = token


class Headers:
    basic = {
        "Authorization": f"Bearer {os.getenv('API_TOKEN')}",
        "X-Task_Id": "api-3"
    }

#     # Если набор хедеров будет динамическимю типа мультиюзерность
#     def basic(self, x_task_id: str):
#         return {
#             "Authorization": f"Bearer {os.getenv('API_TOKEN')}",
#             "X-Task_Id": x_task_id
#         }
#     #Проверим, что все правильно приходит
# print(Headers().basic())


