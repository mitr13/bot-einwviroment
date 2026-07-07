import asyncio
import logging
import sys
import random
import os
from aiogram import Bot, Dispatcher, types
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters.command import Command
from aiogram.types import Message
from aiogram.types.input_file import FSInputFile
from setting_bot import API_TOKEN
from bot_logic import gen_pass,gen_facts,get_duck_image_url
dp = Dispatcher()


@dp.message(Command('start'))
async def send_welcome(message: Message) -> None:
    await message.reply(f"Привет, {message.from_user.full_name}! Я ваш первый Telegram-бот,{bot_name.username}.")
@dp.message(Command('bye'))
async def send_goodbye(message: Message) -> None:
    await message.reply(f"До скорой встречи!")


@dp.message(Command("bad_environment"))
async def send_bad(message: Message) -> None:
    image_path=random.choice(os.listdir("images/bad"))
    photo=FSInputFile(f"images/bad/{image_path}")
    await message.answer_photo(photo=photo,caption="последствия ззагрязнения окружающей среды")
@dp.message(Command("good_environment"))
async def send_good(message: Message) -> None:
    image_path=random.choice(os.listdir("images/good"))
    photo=FSInputFile(f"images/good/{image_path}")
    await message.answer_photo(photo=photo,caption="окружающая среда без загрязнения")

@dp.message()
async def echo_handler(message: types.Message):
    await message.answer(f"Я получил твое сообщение: {message.text}. Но, пока мало что знаю об этом :(")


async def main() -> None:
    global bot_name
    bot = Bot(token=API_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    bot_name= await bot.get_me()
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())