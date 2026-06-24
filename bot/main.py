import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command('start'))
async def start(message: types.Message):
    await message.answer('مرحباً! 👋 أنا بوت المتجر')

async def main():
    print('البوت يعمل!')
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
