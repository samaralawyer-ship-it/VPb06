"""
Модуль конфигурации проекта.
Загружает переменные окружения из файла .env (например, токен бота).
"""

import os
from dotenv import load_dotenv

# Загружаем переменные из файла .env в окружение
load_dotenv()

# Токен телеграм-бота, полученный от @BotFather
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден. Проверьте файл .env")

# Необязательный прокси для доступа к Telegram API (актуально, если api.telegram.org
# заблокирован/фильтруется провайдером). Пример: socks5://user:pass@host:port
PROXY_URL = os.getenv("PROXY_URL") or None
