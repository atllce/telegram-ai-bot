import asyncio
import random
from openai import AsyncOpenAI

# подключение к облачному API Groq
ai_client = AsyncOpenAI(
    base_url="https://api." + "groq.com" + "/openai/v1",
    api_key="ключ",
)

from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "токен"

bot = Bot(token=TOKEN)
dp = Dispatcher()


main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎲 Бросить кубик"), KeyboardButton(text="ℹ️ О боте")],
        [KeyboardButton(text="🎯 Дартс")]
    ],
    resize_keyboard=True  # кнопки
)

# команда старт
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! \n\n"
        "Команды:\n"
        "/start - перезапуск бота\n"
        "/reset - очистить историю",
        reply_markup=main_keyboard
    )

# кнопка бросить кубик
@dp.message(F.text == "🎲 Бросить кубик")
async def roll_dice(message: types.Message):
    await message.answer_dice(emoji="🎲")

# кнопка дартс
@dp.message(F.text == "🎯 Дартс")
async def play_darts(message: types.Message):
    await message.answer_dice(emoji="🎯")

# кнопка о боте
@dp.message(F.text == "ℹ️ О боте")
async def about_bot(message: types.Message):
    await message.answer("Бот на Python и aiogram.")

# приветствие
@dp.message(F.text.lower().contains("привет") | F.text.lower().contains("здарова"))
async def say_hello(message: types.Message):
    if message.from_user.username == "": # можно написать свой username в тг
        await message.answer("О, привет, босс! Готов к работе.")
    else:
        await message.answer("Привет! Могу ли я чем-то вам помочь?")


chat_history = {}

# команда /reset чтобы очистить память
@dp.message(F.text == "/reset")
async def reset_memory(message: types.Message):
    chat_history.pop(message.from_user.id, None)
    await message.answer("Память очищена! О чём поговорим теперь?")
@dp.message()
async def ai_reply(message: types.Message):
    user_id = message.from_user.id

    # для новых пользователей
    if user_id not in chat_history:
        chat_history[user_id] = [
            {
                "role": "system",
                "content": "Ты русский ассистент. Отвечай ИСКЛЮЧИТЕЛЬНО на русском языке."
            }
        ]

    # новое сообщение пользователя в его историю
    chat_history[user_id].append({"role": "user", "content": message.text})

    # отправляет в groq всю историю переписки
    response = await ai_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=chat_history[user_id]
    )

    answer = response.choices[0].message.content

    # сохраняет ответ нейросети в историю
    chat_history[user_id].append({"role": "assistant", "content": answer})

    
    if len(chat_history[user_id]) > 11:
        chat_history[user_id] = [chat_history[user_id][0]] + chat_history[user_id][-10:]


    await message.answer(answer, parse_mode="Markdown")


async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
