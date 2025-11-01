import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# ТОКЕН ТВОЕГО БОТА
BOT_TOKEN = "7998999541:AAFQbsFM2GZJu6JgGMqXk76gTnOqLw0LAuI"

# USERNAME ТВОЕГО КАНАЛА
CHANNEL_USERNAME = "@testrestl"

# Команда /start
async def start(handle: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = """
🔥 Добро пожаловать!

Выбирай раздел из меню ниже 👇
    """
    
    keyboard = [
        ["🎬 Видео уроки"],
        ["📚 Материалы"],  
        ["💡 Поддержка"],
        ["🤖 Другие боты"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await handle.message.reply_text(welcome_text, reply_markup=reply_markup)

# Проверка подписки
async def check_subscription(user_id, context) -> bool:
    try:
        chat_member = await context.bot.get_chat_member(CHANNEL_USERNAME, user_id)
        if chat_member.status in ['member', 'administrator', 'creator']:
            return True
        else:
            return False
    except Exception as e:
        print(f"Ошибка проверки подписки: {e}")
        return False

# Обработчик меню
async def handle_menu(handle: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = handle.message.text
    user_id = handle.effective_user.id
    
    # Проверяем подписку
    is_subscribed = await check_subscription(user_id, context)
    
    if is_subscribed:
        # ДАЕТ ДОСТУП ЕСЛИ ПОДПИСАН
        if user_message == "🎬 Видео уроки":
            response_text = """
✅ ДОСТУП ОТКРЫТ: ВИДЕО УРОКИ

🎥 Вот твои эксклюзивные видео уроки:

[ТВОЯ ССЫЛКА НА ВИДЕО 1] - Основы
[ТВОЯ ССЫЛКА НА ВИДЕО 2] - Продвинутые техники  
[ТВОЯ ССЫЛКА НА ВИДЕО 3] - Секретные фишки

Не забудь поделиться с друзьями! 🔥
            """
        elif user_message == "📚 Материалы":
            response_text = """
✅ ДОСТУП ОТКРЫТ: ПОЛЕЗНЫЕ МАТЕРИАЛЫ

📚 Вот твои эксклюзивные материалы:

[ТВОЯ ССЫЛКА НА PDF 1] - Руководство для начинающих
[ТВОЯ ССЫЛКА НА PDF 2] - Шпаргалки и чек-листы
[ТВОЯ ССЫЛКА НА ФАЙЛ 3] - Дополнительные ресурсы

Сохрани себе чтобы не потерять! 💾
            """
        elif user_message == "💡 Поддержка":
            response_text = """
✅ ДОСТУП ОТКРЫТ: ТЕХПОДДЕРЖКА

👨‍💻 Свяжись с нами:

📧 Email: [ТВОЙ EMAIL]
📱 Telegram: [ТВОЙ TELEGRAM]
🌐 Сайт: [ТВОЙ САЙТ]

⏰ Время ответа: до 24 часов
            """
        elif user_message == "🤖 Другие боты":
            response_text = """
✅ ДОСТУП ОТКРЫТ: ДРУГИЕ БОТЫ

🤖 Вот мои другие полезные боты:

[ССЫЛКА НА БОТА 1] - Описание что делает этот бот
[ССЫЛКА НА БОТА 2] - Описание что делает этот бот
[ССЫЛКА НА БОТА 3] - Описание что делает этот бот

Попробуй их все! 🚀
            """
        
        await handle.message.reply_text(response_text)
    else:
        # НЕ ДАЕТ ДОСТУП ЕСЛИ НЕ ПОДПИСАН
        subscription_text = f"""
🚫 ДОСТУП ЗАКРЫТ!

Ты не подписан на канал {CHANNEL_USERNAME}

Подпишись по кнопке ниже и попробуй снова!
        """
        
        keyboard = [
            ["📢 Подписаться на канал"],
            ["🎬 Видео уроки", "📚 Материалы"],
            ["💡 Поддержка", "🤖 Другие боты"]
        ]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        
        await handle.message.reply_text(subscription_text, reply_markup=reply_markup)

# Обработчик кнопки подписки
async def handle_subscription(handle: Update, context: ContextTypes.DEFAULT_TYPE):
    subscription_text = f"""
📢 Подпишись на канал:
https://t.me/{CHANNEL_USERNAME.replace('@', '')}

После подписки нажми любую кнопку меню для проверки!
    """
    
    keyboard = [
        ["🎬 Видео уроки", "📚 Материалы"],
        ["💡 Поддержка", "🤖 Другие боты"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await handle.message.reply_text(subscription_text, reply_markup=reply_markup)

# Основная функция
def main():
    application = Application.builder().token(BOT_TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.Text(["📢 Подписаться на канал"]), handle_subscription))
    application.add_handler(MessageHandler(filters.Text(["🎬 Видео уроки", "📚 Материалы", "💡 Поддержка", "🤖 Другие боты"]), handle_menu))
    
    print("Бот запущен...")
    application.run_polling()

if __name__ == "__main__":
    main()