"""
Модуль для работы с базой данных SQLite.
Содержит класс Database с методами для создания таблицы,
добавления задач, получения списка задач и экспорта в CSV.
"""

import csv
import sqlite3
from datetime import datetime


class Database:
    """Класс для работы с базой данных задач."""

    def __init__(self, db_path: str = "tasks.db"):
        # check_same_thread=False нужен, чтобы одно соединение можно было
        # использовать из разных обработчиков бота
        self.connection = sqlite3.connect(db_path, check_same_thread=False)
        self.cursor = self.connection.cursor()
        self._create_table()

    def _create_table(self):
        """Создаёт таблицу tasks, если она ещё не существует."""
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                user TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        self.connection.commit()

    def add_task(self, text: str, user: str):
        """Добавляет новую задачу в базу данных."""
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute(
            "INSERT INTO tasks (text, user, created_at) VALUES (?, ?, ?)",
            (text, user, created_at),
        )
        self.connection.commit()

    def get_all_tasks(self):
        """Возвращает список всех задач (все пользователи видят общий список)."""
        self.cursor.execute(
            "SELECT id, text, user, created_at FROM tasks ORDER BY id"
        )
        return self.cursor.fetchall()

    def export_to_csv(self, file_path: str = "tasks_export.csv") -> str:
        """
        Выгружает все задачи в CSV-файл.
        Возвращает путь к созданному файлу.
        """
        tasks = self.get_all_tasks()

        # utf-8-sig, чтобы Excel корректно показывал кириллицу
        with open(file_path, "w", newline="", encoding="utf-8-sig") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["id", "text", "user", "created_at"])
            writer.writerows(tasks)

        return file_path
