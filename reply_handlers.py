from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import KeyboardButton, Message, ReplyKeyboardMarkup

router = Router()


# --- ЗАДАЧА 1 ---
@router.message(Command("task1"))
async def cmd_task1(message: Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Привет"), KeyboardButton(text="Пока")],
            [KeyboardButton(text="Как дела?")],
        ],
        resize_keyboard=True,
    )
    await message.answer("Выберите действие", reply_markup=kb)


@router.message(F.text.in_({"Привет", "Пока", "Как дела?"}))
async def handle_task1_buttons(message: Message):
    responses = {
        "Привет": "Привет! Рад тебя видеть 👋",
        "Пока": "До встречи! Возвращайся скорее 👋",
        "Как дела?": "У меня всё отлично, работаю на полную мощность! А у тебя?",
    }
    await message.answer(responses[message.text])


# --- ЗАДАЧА 2 ---
@router.message(Command("task2"))
async def cmd_task2(message: Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Красный"),
                KeyboardButton(text="Зелёный"),
                KeyboardButton(text="Синий"),
            ]
        ],
        resize_keyboard=True,
    )
    await message.answer("Выберите цвет:", reply_markup=kb)


@router.message(F.text.in_({"Красный", "Зелёный", "Синий"}))
async def handle_task2_colors(message: Message):
    await message.answer(f"Выбранный цвет: {message.text}")
