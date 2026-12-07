from aiogram import Router
from . import start, money_bot, weather_bot, prayer_bot, countries_bot, flag_bot, users_bot

def message_routers():
    router = Router()
    router.include_router(start.router)
    router.include_router(money_bot.router)
    router.include_router(users_bot.router)
    router.include_router(weather_bot.router)
    router.include_router(prayer_bot.router)
    router.include_router(countries_bot.router)
    router.include_router(flag_bot.router)

    return router