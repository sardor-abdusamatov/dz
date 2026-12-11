import random
from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Message
from aiogram.utils.keyboard import InlineKeyboardBuilder

router = Router()


class CalcStates(StatesGroup):
    waiting_for_numbers = State()
    waiting_for_operator = State()


class RandomBtnStates(StatesGroup):
    waiting_for_count = State()


# --- ЗАДАЧА 3: Калькулятор ---
@router.message(Command("task3"))
async def cmd_task3(message: Message, state: FSMContext):
    await state.set_state(CalcStates.waiting_for_numbers)
    await message.answer("Введите два числа через пробел (например: `10 5`):")


@router.message(CalcStates.waiting_for_numbers)
async def calc_get_numbers(message: Message, state: FSMContext):
    parts = message.text.split()
    if len(parts) != 2:
        await message.answer("Ошибка! Введите ровно два числа через пробел:")
        return

    try:
        num1 = float(parts[0])
        num2 = float(parts[1])
    except ValueError:
        await message.answer("Ошибка! Нужно ввести числа (например: `12 4`):")
        return

    await state.update_data(num1=num1, num2=num2)
    await state.set_state(CalcStates.waiting_for_operator)

    builder = InlineKeyboardBuilder()
    for op in ["+", "-", "*", "/"]:
        builder.button(text=op, callback_data=f"calc_op:{op}")
    builder.adjust(4)

    await message.answer("Выберите оператор:", reply_markup=builder.as_markup())


@router.callback_query(CalcStates.waiting_for_operator, F.data.startswith("calc_op:"))
async def calc_execute(callback: CallbackQuery, state: FSMContext):
    op = callback.data.split(":")[1]
    data = await state.get_data()
    num1, num2 = data["num1"], data["num2"]

    n1_str = int(num1) if num1.is_integer() else num1
    n2_str = int(num2) if num2.is_integer() else num2

    if op == "+":
        res = num1 + num2
    elif op == "-":
        res = num1 - num2
    elif op == "*":
        res = num1 * num2
    elif op == "/":
        if num2 == 0:
            await callback.message.answer("Ошибка: деление на ноль невозможно!")
            await state.clear()
            await callback.answer()
            return
        res = round(num1 / num2, 4)

    res_str = int(res) if isinstance(res, float) and res.is_integer() else res

    await callback.message.answer(f"Решение: {n1_str} {op} {n2_str} = {res_str}")
    await state.clear()
    await callback.answer()


# --- ЗАДАЧА 4: Команда /numbers ---
@router.message(Command("numbers"))
async def cmd_numbers(message: Message, state: FSMContext):
    await state.set_state(RandomBtnStates.waiting_for_count)
    await message.answer("Введите количество кнопок (целое число от 1 до 20):")


@router.message(RandomBtnStates.waiting_for_count)
async def generate_random_buttons(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Пожалуйста, введите положительное целое число:")
        return

    count = int(message.text)
    if not (1 <= count <= 20):
        await message.answer("Введите число от 1 до 20:")
        return

    builder = InlineKeyboardBuilder()
    for _ in range(count):
        rand_num = random.randint(1, 100)
        builder.button(text=str(rand_num), callback_data=f"rand_num:{rand_num}")
    builder.adjust(4)

    await message.answer(
        f"Число: {count} — сгенерировано кнопок: {count}",
        reply_markup=builder.as_markup(),
    )
    await state.clear()


@router.callback_query(F.data.startswith("rand_num:"))
async def handle_random_btn_click(callback: CallbackQuery):
    num = callback.data.split(":")[1]
    await callback.message.answer(f"Вы нажали на случайное число: {num}")
    await callback.answer()


# --- ЗАДАЧА 5: Языки программирования ---
@router.message(Command("task5"))
async def cmd_task5(message: Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Python", callback_data="lang:Python"),
                InlineKeyboardButton(text="Java", callback_data="lang:Java"),
                InlineKeyboardButton(text="JavaScript", callback_data="lang:JavaScript"),
            ]
        ]
    )
    await message.answer("Выберите язык программирования", reply_markup=kb)


@router.callback_query(F.data.startswith("lang:"))
async def handle_task5_lang(callback: CallbackQuery):
    lang = callback.data.split(":")[1]
    await callback.message.answer(f"Вы выбрали {lang}")
    await callback.answer()


# --- ЗАДАЧА 6: Цифры 1–6 (по 3 в ряду) ---
@router.message(Command("task6"))
async def cmd_task6(message: Message):
    builder = InlineKeyboardBuilder()
    for i in range(1, 7):
        builder.button(text=str(i), callback_data=f"digit:{i}")
    builder.adjust(3)

    await message.answer("Выберите цифру:", reply_markup=builder.as_markup())


@router.callback_query(F.data.startswith("digit:"))
async def handle_task6_digit(callback: CallbackQuery):
    digit = callback.data.split(":")[1]
    await callback.message.answer(f"Вы нажали на кнопку {digit}")
    await callback.answer()


# --- ЗАДАЧА 7: Навигация ---
@router.message(Command("task7"))
async def cmd_task7(message: Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="⬅️ Назад", callback_data="nav:back"),
                InlineKeyboardButton(text="🏠 Главная", callback_data="nav:home"),
                InlineKeyboardButton(text="➡️ Вперёд", callback_data="nav:next"),
            ]
        ]
    )
    await message.answer("Навигация по страницам:", reply_markup=kb)


@router.callback_query(F.data.startswith("nav:"))
async def handle_task7_nav(callback: CallbackQuery):
    action = callback.data.split(":")[1]
    pages = {
        "back": "Предыдущая страница",
        "home": "Главная страница",
        "next": "Следующая страница",
    }
    await callback.message.answer(pages[action])
    await callback.answer()
