"""
Обработчики (роуты) команд пользователя:
/start, /add, /list, /list_csv.
"""

import os

from aiogram import Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from database.db import Database
from handlers.states import AddTaskState
from keyboards.keyboards import main_keyboard

# Роутер собирает все обработчики этого модуля, main.py подключает его к диспетчеру
router = Router()

# Один общий объект базы данных на весь бот
db = Database()


@router.message(Command("start"))
async def cmd_start(message: types.Message):
    """/start — приветствует пользователя и показывает клавиатуру с командами."""
    await message.answer(
        "Привет! Я бот для командной работы над задачами.\n\n"
        "/add — добавить новую задачу\n"
        "/list — показать список всех задач\n"
        "/list_csv — выгрузить список задач в CSV-файл",
        reply_markup=main_keyboard(),
    )


@router.message(Command("add"))
async def cmd_add(message: types.Message, state: FSMContext):
    """/add — запускает сценарий добавления задачи: просит ввести текст."""
    await message.answer("Введите текст задачи:")
    await state.set_state(AddTaskState.waiting_for_text)


@router.message(AddTaskState.waiting_for_text)
async def process_task_text(message: types.Message, state: FSMContext):
    """
    Срабатывает, когда бот находится в состоянии waiting_for_text.
    Сохраняет введённый пользователем текст как новую задачу.
    """
    text = message.text
    # Если у пользователя нет username, используем его имя
    user = message.from_user.username or message.from_user.full_name

    db.add_task(text=text, user=user)

    await message.answer(f"Задача добавлена: «{text}»")
    await state.clear()  # выходим из состояния ожидания


@router.message(Command("list"))
async def cmd_list(message: types.Message):
    """/list — выводит список всех задач общего списка."""
    tasks = db.get_all_tasks()

    if not tasks:
        await message.answer("Список задач пока пуст. Добавьте первую задачу командой /add")
        return

    lines = [
        f"№{task_id} | {text} | добавил: {user} | {created_at}"
        for task_id, text, user, created_at in tasks
    ]
    await message.answer("\n".join(lines))


@router.message(Command("list_csv"))
async def cmd_list_csv(message: types.Message):
    """/list_csv — отправляет пользователю CSV-файл со всеми задачами."""
    tasks = db.get_all_tasks()

    if not tasks:
        await message.answer("Список задач пуст, экспортировать нечего.")
        return

    file_path = db.export_to_csv()

    await message.answer_document(
        types.FSInputFile(file_path),
        caption="Список задач в формате CSV",
    )

    os.remove(file_path)  # удаляем временный файл после отправки
