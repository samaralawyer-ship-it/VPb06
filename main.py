"""
Точка входа в проект.
Запускает телеграм-бота на long polling.
"""

import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN, PROXY_URL
from handlers.handlers import router

# Настраиваем базовое логирование, чтобы видеть, что происходит с ботом
logging.basicConfig(level=logging.INFO)


async def main():
    # Если в .env указан PROXY_URL (например, при блокировке api.telegram.org
    # провайдером), запросы к Telegram будут идти через этот прокси
    session = AiohttpSession(proxy=PROXY_URL) if PROXY_URL else None
    bot = Bot(token=BOT_TOKEN, session=session)
    storage = MemoryStorage()  # хранилище состояний FSM (в памяти)
    dp = Dispatcher(storage=storage)

    # Подключаем роутер со всеми обработчиками команд
    dp.include_router(router)

    # Игнорируем сообщения, отправленные боту, пока он был выключен
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    # На Windows стандартный ProactorEventLoop иногда конфликтует с VPN-клиентами
    # и антивирусами (перехват overlapped-сокетов), что даёт WinError 121.
    # SelectorEventLoop работает через обычные сокеты и не имеет этой проблемы.
    loop_factory = asyncio.SelectorEventLoop if sys.platform == "win32" else None
    asyncio.run(main(), loop_factory=loop_factory)
