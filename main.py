import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv

from handlers import inline_handlers, reply_handlers

load_dotenv()


async def cmd_start(message: Message):
    await message.answer(
        "Доступные команды для проверки задач:\n"
        "/task1 — Приветствие (Reply)\n"
        "/task2 — Выбор цвета (Reply)\n"
        "/task3 — Калькулятор (FSM + Inline)\n"
        "/numbers — Случайные кнопки (FSM + Inline)\n"
        "/task5 — Языки программирования (Inline)\n"
        "/task6 — Сетка кнопок 1–6 (Inline)\n"
        "/task7 — Навигация (Inline)"
    )


async def main():
    logging.basicConfig(level=logging.INFO)

    token = os.getenv("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN не найден! Проверьте файл .env")

    bot = Bot(token=token)
    dp = Dispatcher()

    dp.message.register(cmd_start, Command("start"))
    dp.include_routers(reply_handlers.router, inline_handlers.router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
