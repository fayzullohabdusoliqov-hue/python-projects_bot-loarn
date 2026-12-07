import requests
from aiogram import Router, types, F
router = Router()

try:
    data = requests.get("https://restcountries.conventus.de/v3.1/all?fields=name,capital,population,flags")
    res = data.json()

    @router.message(F.text == "Watch Flags")
    async def flags(message: types.Message):
        await message.answer_photo(photo=f"{res[0]['png']}")
except requests.exceptions.ConnectTimeout:
    @router.message(F.text == "Watch Flags")
    async def flags(message: types.Message):
        await message.answer("API da muamo")
