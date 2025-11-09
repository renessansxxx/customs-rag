from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import requests
import os

bot = Bot(token=os.getenv("TELEGRAM_BOT_TOKEN"))
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Привет Задай вопрос по таможенному законодательству.")

@dp.message()
async def handle_query(message: types.Message):
    query = message.text
    response = requests.post("http://backend:8000/api/query", json={"query": query})
    await message.answer(response.json()["response"])

if __name__ == "__main__":
    dp.run_polling(bot)
