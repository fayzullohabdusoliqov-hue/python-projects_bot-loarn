import requests
from aiogram import Router, F, types

router = Router()
res = requests.get(url="https://restcountries.com/v3.1/alpha/UZB")
data = res.json()

@router.message(F.text == "Watch UZB")
async def uzb(message: types.Message):
    if data['success']:
        await message.answer(f"""
        Davlat cca2: {data['cca2']} 
        Poytahti: {data['capital'][0]}
        Region: {data['region']}
        Chegaradosh davlatlar: {data['borders']}
        Egalaydigan yuzi: {data['area']}
        """)
    else:
        await message.answer("API da muamo bor")