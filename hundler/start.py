from aiogram.filters import Command
from aiogram import Router, types
from keyboard.default_keyboard import main_board

router = Router()
@router.message(Command("start"))
async def start(message: types.Message):
    name = message.from_user.first_name
    await message.answer(text=f"Salom, {name}! Bo'tni tanlang va ishga tushiring.",
                         reply_markup=main_board())