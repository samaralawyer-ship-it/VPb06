"""
Состояния FSM (Finite State Machine) для сценария добавления задачи.
"""

from aiogram.fsm.state import State, StatesGroup


class AddTaskState(StatesGroup):
    """Состояния сценария добавления новой задачи."""

    waiting_for_text = State()  # бот ждёт от пользователя текст задачи
