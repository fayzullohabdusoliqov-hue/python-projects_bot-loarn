import asyncio
from aiogram import Bot, Dispatcher, Router
from hundler import message_routers

TOKEN = "9297745143:AAGexqu2Tr6fdZhc2dVH6_qeWL3-uM9rThY"
bot = Bot(token=TOKEN)
dp = Dispatcher()
router = Router()

async def main():
    router_handler = message_routers()
    dp.include_router(router_handler)
    await dp.start_polling(bot)
asyncio.run(main())