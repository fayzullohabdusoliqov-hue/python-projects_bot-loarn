import requests
from aiogram import Router, F, types

router = Router()
data = requests.get("https://v6.exchangerate-api.com/v6/306d6194bfc8bf4e3a79872a/pair/USD/UZS")
res = data.json()
conversion = res['conversion_rate']

@router.message(F.text == "Watch Money")
async def money(message: types.Message):
    await message.answer(f"Hozirgi kunda USD/UZS larning nisbati {round(conversion, 2)} ga teng")
