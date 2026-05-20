import logging
from logging.handlers import RotatingFileHandler

# создаем основной логгер
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Хэндлер для записи в файл
# file_handler = logging.FileHandler("app.log")
# file_handler.setLevel(logging.DEBUG)

# Хэндлер для записи в файл, который будет создавать файл, при заполнении памяти которого
# будет создан новый файл  (заданное количество файлов логов)
file_handler = RotatingFileHandler(
    filename= 'logs/api_requests.log', # Имя файла
    maxBytes=5*1024*1024, # Максимальный размер файла в байтах (5 МБ)
    backupCount=5 # Количество резервных копий
)
file_handler.setLevel(logging.DEBUG)


# Формат логов
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
file_handler.setFormatter(formatter)


# Добавим хэрдлер к логгеру
logger.addHandler(file_handler)


# # Хэндлер для консоли
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
logger.addHandler(console_handler)
console_handler.setFormatter(formatter)


# При ввызове ворнинга мы получим сообщения и в терминал и в файл логов,
# но в терминал пойдет сообщение уровня ИНФО, а в файл пойдет уровня ДЕБАГ
logger.warning("Warning!")