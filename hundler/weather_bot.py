import requests
from aiogram import Router, F, types

data = requests.get("https://air-quality-api.open-meteo.com/v1/air-quality?latitude=41.31&longitude=69.28&current=us_aqi,pm2_5,pm10")
res = data.json()

router = Router()
@router.message(F.text == "Watch Weather")
async def weather(message: types.Message):
    await message.answer("Ob-havo ma'lumotlari:")
    await message.answer(f"Vaqt manzili: {res['timezone']}")
    await message.answer(f"Hozirgi vaqt: {res['current']['time']}")
    await message.answer(f"Havo harorati: {res['current']['pm10']}")