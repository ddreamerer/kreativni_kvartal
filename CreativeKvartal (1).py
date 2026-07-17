import telebot
from datetime import datetime

# Токен бота
BOT_TOKEN = "8807146307:AAFLGI5DBzjNPnWWUxQ0qHjfY5Yb_XpnyOE"
bot = telebot.TeleBot(BOT_TOKEN)

# Ваш Telegram ID (можно узнать у бота @userinfobot)
YOUR_TELEGRAM_ID = 7064145710

# Словарь для хранения временных данных пользователя
user_data = {}


# Формирование красивого сообщения для отправки менеджеру
def format_order_message(user_id, username, direction, description, contact):
    # Смайлики для направлений
    direction_emojis = {
        "🍕 Доставка еды": "🍕",
        "🎵 Организация концертов": "🎵",
        "💻 IT-услуги": "💻"
    }
    
    emoji = direction_emojis.get(direction, "📌")
    
    message = (
        f"📩 **НОВАЯ ЗАЯВКА!**\n"
        f"{'=' * 30}\n"
        f"🕐 Время: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}\n"
        f"🆔 User ID: `{user_id}`\n"
        f"👤 Имя: @{username if username != 'Без username' else 'Не указан'}\n"
        f"{'=' * 30}\n"
        f"{emoji} **Направление:** {direction}\n"
        f"📝 **Описание:**\n{description}\n"
        f"📞 **Контакты:** {contact}\n"
        f"{'=' * 30}"
    )
    return message


# Отправка уведомления администратору (в этот же чат)
def send_notification(user_id, username, direction, description, contact):
    try:
        # Отправляем основное сообщение
        message_text = format_order_message(user_id, username, direction, description, contact)
        bot.send_message(YOUR_TELEGRAM_ID, message_text, parse_mode="Markdown")
        
        # Отправляем кнопку для быстрого ответа клиенту
        markup = telebot.types.InlineKeyboardMarkup()
        btn = telebot.types.InlineKeyboardButton(
            text="💬 Ответить клиенту",
            url=f"tg://user?id={user_id}"
        )
        markup.add(btn)
        bot.send_message(
            YOUR_TELEGRAM_ID,
            "🔗 Нажмите на кнопку, чтобы ответить клиенту:",
            reply_markup=markup
        )
        return True
    except Exception as e:
        print(f"❌ Ошибка отправки уведомления: {e}")
        return False


# Функция для получения подсказки в зависимости от направления
def get_hint(direction):
    hints = {
        "🍕 Доставка еды": (
            "🍕 **Что указать в описании:**\n\n"
            "• 📋 Какие блюда вы хотите заказать\n"
            "• 🔢 Количество порций\n"
            "• 🏠 Адрес доставки\n"
            "• ⏰ Время доставки\n"
            "• 📝 Особые пожелания (аллергии, предпочтения)"
        ),
        "🎵 Организация концертов": (
            "🎵 **Что указать в описании:**\n\n"
            "• 📅 Дата и время мероприятия\n"
            "• 📍 Город и площадка\n"
            "• 🎤 Исполнители или группа\n"
            "• 💰 Бюджет\n"
            "• 👥 Количество зрителей\n"
            "• 🎶 Жанр музыки и формат"
        )
    }
    return hints.get(direction, "Опишите подробнее, что вам нужно")


# Функция для получения подсказки по IT-подкатегории
def get_it_hint(subcategory):
    hints = {
        "🌐 Разработка сайтов": (
            "🌐 **Что указать для разработки сайта:**\n\n"
            "• 🎯 Тип сайта (лендинг/интернет-магазин/корпоративный/портал)\n"
            "• 🎨 Есть ли дизайн-макет\n"
            "• 📱 Адаптивность (мобильная версия)\n"
            "• 🛒 Нужна ли корзина/оплата\n"
            "• 🔗 Интеграции (CRM/API/соцсети)\n"
            "• ⏳ Сроки реализации\n"
            "• 💰 Бюджет"
        ),
        "🤖 Разработка ботов": (
            "🤖 **Что указать для разработки бота:**\n\n"
            "• 🎯 Тип бота (Telegram/ВК/Discord/другой)\n"
            "• 📋 Функционал бота\n"
            "• 👥 Для кого (бизнес/личное/образовательное)\n"
            "• 🔗 Интеграции с другими сервисами\n"
            "• ⏳ Сроки реализации\n"
            "• 💰 Бюджет"
        ),
        "📱 Мобильные приложения": (
            "📱 **Что указать для мобильного приложения:**\n\n"
            "• 📲 Платформа (iOS/Android/оба)\n"
            "• 🎯 Назначение приложения\n"
            "• 🎨 Есть ли дизайн-макет\n"
            "• 🔗 Интеграции (API/базы данных)\n"
            "• 👥 Для кого (B2B/B2C)\n"
            "• ⏳ Сроки реализации\n"
            "• 💰 Бюджет"
        ),
        "🎨 UI/UX Дизайн": (
            "🎨 **Что указать для UI/UX дизайна:**\n\n"
            "• 🎯 Тип проекта (сайт/приложение/программа)\n"
            "• 🎨 Стиль и цветовая гамма\n"
            "• 📱 Количество экранов/страниц\n"
            "• 👥 Целевая аудитория\n"
            "• 🖥 Есть ли референсы\n"
            "• ⏳ Сроки реализации\n"
            "• 💰 Бюджет"
        ),
        "☁️ Облачные решения": (
            "☁️ **Что указать для облачных решений:**\n\n"
            "• 🎯 Тип решения (хостинг/хранилище/вычисления)\n"
            "• 💾 Объем данных\n"
            "• 👥 Количество пользователей\n"
            "• 🔒 Требования к безопасности\n"
            "• ⏳ Сроки реализации\n"
            "• 💰 Бюджет"
        ),
        "🔧 Техническая поддержка": (
            "🔧 **Что указать для техподдержки:**\n\n"
            "• 🎯 Тип поддержки (проект/продукт/инфраструктура)\n"
            "• 🕐 Режим работы (24/7/рабочие часы)\n"
            "• 👥 Количество специалистов\n"
            "• 📋 Объем задач\n"
            "• ⏳ Сроки реализации\n"
            "• 💰 Бюджет"
        )
    }
    return hints.get(subcategory, "Опишите подробнее, что вам нужно")


# Стартовое меню с Inline кнопками
@bot.message_handler(commands=["start"])
def send_welcome(message):
    user_id = message.from_user.id
    username = message.from_user.username or "Без username"

    # Инициализация данных пользователя
    user_data[user_id] = {"username": username}

    # Создаём Inline клавиатуру с кнопками-направлениями
    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    btn1 = telebot.types.InlineKeyboardButton("🍕 Доставка еды", callback_data="food")
    btn2 = telebot.types.InlineKeyboardButton("🎵 Организация концертов", callback_data="concert")
    btn3 = telebot.types.InlineKeyboardButton("💻 IT-услуги", callback_data="it")
    markup.add(btn1, btn2, btn3)

    bot.send_message(
        message.chat.id,
        "🏙️ Добро пожаловать в Креативный Квартал!\n\n"
        "Мы — пространство, где рождаются идеи и реализуются проекты.\n\n"
        "🎯 **Наши направления:**\n"
        "🍕 Доставка еды — вкусно и быстро\n"
        "🎵 Организация концертов — музыка, драйв, эмоции\n"
        "💻 IT-услуги — разработка и технологии\n\n"
        "👇 **Выберите направление, по которому хотите оставить заявку:**",
        reply_markup=markup,
        parse_mode="Markdown"
    )


# Обработка нажатия на Inline кнопки (основные направления)
@bot.callback_query_handler(func=lambda call: call.data in ["food", "concert", "it"])
def handle_callback(call):
    user_id = call.from_user.id
    
    # Соответствие callback_data -> текст направления
    directions = {
        "food": "🍕 Доставка еды",
        "concert": "🎵 Организация концертов",
        "it": "💻 IT-услуги"
    }
    
    direction = directions[call.data]
    user_data[user_id]["direction"] = direction

    # Убираем клавиатуру (редактируем сообщение)
    bot.edit_message_reply_markup(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        reply_markup=None
    )

    # Отвечаем на callback (чтобы убрать "часики" на кнопке)
    bot.answer_callback_query(call.id)

    # Если выбрали IT - показываем подкатегории
    if call.data == "it":
        markup = telebot.types.InlineKeyboardMarkup(row_width=2)
        btn1 = telebot.types.InlineKeyboardButton("🌐 Разработка сайтов", callback_data="it_website")
        btn2 = telebot.types.InlineKeyboardButton("🤖 Разработка ботов", callback_data="it_bots")
        btn3 = telebot.types.InlineKeyboardButton("📱 Мобильные приложения", callback_data="it_apps")
        btn4 = telebot.types.InlineKeyboardButton("🎨 UI/UX Дизайн", callback_data="it_design")
        btn5 = telebot.types.InlineKeyboardButton("☁️ Облачные решения", callback_data="it_cloud")
        btn6 = telebot.types.InlineKeyboardButton("🔧 Техподдержка", callback_data="it_support")
        btn_back = telebot.types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_menu")
        markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn_back)
        
        bot.send_message(
            call.message.chat.id,
            "💻 **Выберите тип IT-услуги:**",
            reply_markup=markup,
            parse_mode="Markdown"
        )
    else:
        # Для доставки еды и концертов
        hint = get_hint(direction)
        bot.send_message(
            call.message.chat.id,
            f"✅ Вы выбрали: **{direction}**\n\n"
            f"{hint}\n\n"
            "✏️ **Напишите ваше описание:**",
            parse_mode="Markdown"
        )
        # Регистрируем следующий шаг - ожидание описания
        bot.register_next_step_handler(call.message, handle_description)


# Обработка выбора IT-подкатегории
@bot.callback_query_handler(func=lambda call: call.data.startswith("it_"))
def handle_it_subcategory(call):
    user_id = call.from_user.id
    
    # Соответствие callback_data -> текст подкатегории
    it_subcategories = {
        "it_website": "🌐 Разработка сайтов",
        "it_bots": "🤖 Разработка ботов",
        "it_apps": "📱 Мобильные приложения",
        "it_design": "🎨 UI/UX Дизайн",
        "it_cloud": "☁️ Облачные решения",
        "it_support": "🔧 Техническая поддержка"
    }
    
    subcategory = it_subcategories.get(call.data, "IT-услуги")
    user_data[user_id]["direction"] = f"💻 {subcategory}"

    # Убираем клавиатуру (редактируем сообщение)
    bot.edit_message_reply_markup(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        reply_markup=None
    )

    # Отвечаем на callback
    bot.answer_callback_query(call.id)

    # Получаем подсказку для выбранной подкатегории
    hint = get_it_hint(subcategory)

    bot.send_message(
        call.message.chat.id,
        f"✅ Вы выбрали: **{subcategory}**\n\n"
        f"{hint}\n\n"
        "✏️ **Напишите ваше описание:**",
        parse_mode="Markdown"
    )

    # Регистрируем следующий шаг - ожидание описания
    bot.register_next_step_handler(call.message, handle_description)


# Обработка кнопки "Назад" в IT-подкатегориях
@bot.callback_query_handler(func=lambda call: call.data == "back_to_menu")
def back_to_menu(call):
    bot.answer_callback_query(call.id)
    
    # Убираем клавиатуру у текущего сообщения
    bot.edit_message_reply_markup(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        reply_markup=None
    )
    
    # Показываем главное меню
    send_welcome(call.message)


# Обработка описания запроса
def handle_description(message):
    user_id = message.from_user.id
    description = message.text

    user_data[user_id]["description"] = description

    bot.send_message(
        message.chat.id,
        "📞 **Отлично! Теперь укажите ваши контактные данные:**\n\n"
        "• Телефон (например: +375000000000)\n"
        "• Email (например: user@example.com)\n"
        "• Или ссылку на Telegram (например: @username)",
        parse_mode="Markdown"
    )

    bot.register_next_step_handler(message, handle_contact)


# Обработка контактных данных и отправка уведомления
def handle_contact(message):
    user_id = message.from_user.id
    contact = message.text

    # Получаем все данные из временного хранилища
    data = user_data.get(user_id, {})
    username = data.get("username", "Без username")
    direction = data.get("direction", "Не указано")
    description = data.get("description", "Не указано")

    # Отправляем уведомление администратору (в этот же чат)
    notification_sent = send_notification(user_id, username, direction, description, contact)

    # Очищаем данные пользователя
    user_data.pop(user_id, None)

    # Финальное сообщение клиенту с кнопкой "Новая заявка"
    markup = telebot.types.InlineKeyboardMarkup()
    btn = telebot.types.InlineKeyboardButton("📝 Новая заявка", callback_data="new_order")
    markup.add(btn)

    if notification_sent:
        bot.send_message(
            message.chat.id,
            "🎉 **Спасибо! Ваша заявка принята!**\n\n"
            f"📌 **Направление:** {direction}\n"
            f"📝 **Описание:** {description}\n"
            f"📞 **Контакты:** {contact}\n\n"
            "Менеджер Креативного Квартала свяжется с вами в ближайшее время.",
            reply_markup=markup,
            parse_mode="Markdown"
        )
    else:
        bot.send_message(
            message.chat.id,
            "⚠️ Извините, произошла техническая ошибка при отправке заявки.\n"
            "Пожалуйста, попробуйте ещё раз или свяжитесь с нами напрямую.",
            reply_markup=markup
        )


# Обработка кнопки "Новая заявка"
@bot.callback_query_handler(func=lambda call: call.data == "new_order")
def new_order(call):
    # Убираем клавиатуру у старого сообщения
    bot.edit_message_reply_markup(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        reply_markup=None
    )
    bot.answer_callback_query(call.id)
    # Отправляем новое приветственное сообщение
    send_welcome(call.message)


# Обработка всех остальных сообщений
@bot.message_handler(func=lambda message: True)
def handle_other(message):
    # Если это администратор, не отвечаем на его сообщения (чтобы не мешать)
    if message.from_user.id == YOUR_TELEGRAM_ID:
        return
    
    # Если пользователь ввел что-то не по кнопкам
    bot.send_message(
        message.chat.id,
        "❓ Пожалуйста, воспользуйтесь кнопками в сообщении.\n"
        "Если хотите начать заново, нажмите /start",
    )


# Запуск бота
if __name__ == "__main__":
    print("✅ Бот Креативного Квартала запущен...")
    print(f"📨 Уведомления будут приходить в этот же чат (ваш ID: {YOUR_TELEGRAM_ID})")
    bot.infinity_polling()
