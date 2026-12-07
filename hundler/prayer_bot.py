import requests
from aiogram import Router, F, types

router = Router()
res = requests.get("https://api.aladhan.com/v1/timingsByCity/02-12-2026?city=Tashkent&country=Uzbekistan")
data = res.json()

@router.message(F.text == "Watch Prayer")
async def prayer(message: types.Message):
    await message.answer(f"Fajr: {data['data']['timings']['Fajr']}")
    await message.answer(f"Sunrise: {data['data']['timings']['Sunrise']}")
    await message.answer(f"Dhuhr: {data['data']['timings']['Dhuhr']}")
    await message.answer(f"Asr: {data['data']['timings']['Asr']}")
    await message.answer(f"Sunset: {data['data']['timings']['Sunset']}")
    await message.answer(f"Maghrib: {data['data']['timings']['Maghrib']}")