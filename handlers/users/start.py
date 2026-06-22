from itertools import count
from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from loader import db
from groq import Groq
from data.config import GROQ_API_KEY
from filters.admin import IsAdmin

start_router = Router()

client = Groq(api_key=GROQ_API_KEY)


@start_router.message(CommandStart())
async def start(message: Message):
    await message.answer(f"Hello {message.from_user.first_name}")

    try:
        db.add_user(
            id=message.from_user.id,
            name=message.from_user.full_name,
            username=message.from_user.username,
        )
    except Exception as e:
        print(e)


@start_router.message(Command("reklama"), IsAdmin())
async def start_reklama(message: Message):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": "Напиши короткую рекламную рассылку для пользователей Telegram-бота, которые давно не заходили."
            }
        ]
    )

    text = response.choices[0].message.content
    await message.answer(text)


@start_router.message()
async def ai_chat(message: Message):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": message.text
                }
            ]
        )

        text = response.choices[0].message.content
        await message.answer(text)

    except Exception as e:
        print(e)
        await message.answer("Ошибка при обращении к ИИ.")