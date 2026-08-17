"""
Модуль с клавиатурами для телеграм-бота.
"""

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def main_keyboard() -> ReplyKeyboardMarkup:
    """Главная клавиатура с кнопками для основных команд бота."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="/add")],
            [KeyboardButton(text="/list"), KeyboardButton(text="/list_csv")],
        ],
        resize_keyboard=True,
    )
