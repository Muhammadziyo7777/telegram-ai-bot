import os
import asyncio

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()
client = OpenAI(api_key=OPENAI_API_KEY)


@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Salom! 👋\n\n"
        "Men AI yordamchiman 🤖\n"
        "Menga istalgan savolingizni yozing."
    )


@dp.message(Command("clear"))
async def clear(message: types.Message):
    await message.answer("Suhbat tarixi tozalandi 🧹")


@dp.message()
async def ai_answer(message: types.Message):
    try:
        response = client.responses.create(
            model="gpt-5-mini",
            input=message.text
        )

        answer = response.output_text
        await message.answer(answer)

    except Exception as e:
        print(e)
        await message.answer(
            "Kechirasiz, hozir AI bilan bog‘lanishda xatolik yuz berdi. 😔"
        )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
