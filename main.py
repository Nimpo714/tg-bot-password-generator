import logging, string, random
from aiogram import Bot, Dispatcher, executor, types

BOT_TOKEN = "123456:Bot_Bot_VAsh_bot_tok"

logging.basicConfig(level=logging.DEBUG)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

# -- Генератор паролей
def gen_password(length=12):
    if length < 12:  # -- Слишком маленький пароль
        return "Пароль слишком маленький!"
    if length > 90:  # -- Слишком большой пароль
        return "Пароль слишком большой!"
    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(chars) for _ in range(length))

# -- Стартовая функция
@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("Привет я бот для генерации паролей отправь\n/p <длина не менее 12>")

# -- Генерация пароля
@dp.message_handler(commands=['p', 'password'])
async def password_gen(message: types.Message):
    user_message = message.text.split() # example: ['/p', '12']
    try:
        password = gen_password(int(user_message[1])) # Создаём пароль
        if "слишком" in password:  # Проверяем пароль
             await message.answer(password)
        else:
            safe_password = password.replace('.', '\\.').replace('-', '\\-').replace('!', '\\!').replace('#', '\\#').replace('_', '\\_').replace('*', '\\*').replace('[', '\\[')
            # Исправляем все символы которые попадают под обработку MarkdownV2
            await message.answer(f"Your password: \n`{safe_password}`", parse_mode="MarkdownV2")
    except ValueError:  # Ошибки в комманде
        await message.answer("Неверный формат длины. Используйте число.")
    except Exception as e:  # Ловим ошибки
        await message.answer(f"Произошла ошибка: {e}")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)

