from itertools import count
from zipfile import compressor_names

from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from loader import db,bot
# from keyboards.default.main import main
from filters.admin import IsAdmin
import asyncio

start_router = Router()
@start_router.message(CommandStart())
async def start(message: Message):
    await message.answer(f"Hello {message.from_user.first_name}", reply_markup=main)
    try:
        db.add_user(
            id = message.from_user.id,
            name = message.from_user.full_name,
            username = message.from_user.username,
        )
    except Exception as e:
        print(e)



# @start_router.message(F.text=='👤users', IsAdmin())
# async def users_count(message: Message):
#     count = db.count_users()
#     text = f"🔞Bot statistics\n\n Вашем боту <b>{count[0]}</b> людей есть"
#     await message.answer(text)

@start_router.message(Command('rek'), IsAdmin())
async def start_rek(message: Message):
    users = db.select_all_users()
    video='BAACAgIAAxkBAAIIDGomkcvgiqKUzDUoa89b6Aw6twABXgADmQACZCo5SX57H3plkjfhOwQ'
    for user in users:
        try:
            await bot.send_video(user[0], video, caption='shoma')
        except Exception as e:
            print(e)
        await asyncio.sleep(0.5)


# @start_router.message(F.text == "📢Рассылка", IsAdmin())
# async def rec_function(message: Message):
#     users = db.select_all_users()
#     try:
#         for user in users:
#             await bot.send_message(user[0], text='shoma')
#             await asyncio.sleep(0.5)
#     except Exception as e:
#         print(e)



