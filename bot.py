import telebot
from telebot import types
from datetime import datetime, timedelta

# ==== ТВОЙ ТОКЕН ====
BOT_TOKEN = "8695616011:AAFK3TtRTG_W0arPuaV_UtwCsWe2ukNMtdY"

bot = telebot.TeleBot(BOT_TOKEN)

# ============ ТЕКСТЫ ЭКРАНОВ ============

TXT_MAIN_MENU = "👋 Добро пожаловать!\nЗдесь вы узнаете, как подготовиться к колоноскопии с Эзикленом.\n\nВыберите раздел:"

TXT_NUTRITION = """🍽 Рекомендации по питанию

📅 За 3–4 дня до исследования

✅ Разрешено:
• Нежирное мясо, птица, рыба
• Яйца
• Сыр
• Йогурт без добавок
• Сметана
• Сливочное масло
• Картофельное пюре
• Макароны
• Прозрачный бульон
• Мёд (но не в сотах)
• Шоколад
• Чай
• Кофе
• Вода
• Прозрачные соки без мякоти

❌ Нельзя:
• Все овощи
• Все фрукты
• Ягоды
• Зелень
• Каши
• Крупы
• Бобовые
• Орехи
• Семечки
• Хлеб
• Выпечку
• Колбасы
• Консервы
• Грибы
• Газированные напитки
• Морепродукты

📅 Накануне исследования

🍽 Если колоноскопия в первой половине дня — разрешён лёгкий завтрак и обед из разрешённых продуктов ДО 12:00. После 12:00 — только разрешённые жидкости.
🍽 Если колоноскопия во второй половине дня — разрешён лёгкий завтрак и обед из разрешённых продуктов ДО 15:00. После 15:00 — только разрешённые жидкости.

⚠️ За 3 дня до исследования отменить препараты железа и висмута.
⚠️ Сердечные препараты и гормоны отменять НЕ надо.
⚠️ При запорах диету рекомендуется соблюдать до 5 дней + Форлакс.
"""

TXT_HOW_TO_PREPARE = """🥤 Как приготовить Эзиклен

⚠️ Повторить для каждого флакона:

1️⃣ Вылейте содержимое 1 флакона в мерный стакан.
2️⃣ Долейте воду до отметки 500 мл.
3️⃣ Выпейте раствор медленно за 30–60 минут.
4️⃣ Затем выпейте 1 литр разрешённой прозрачной жидкости.

❄️ Совет
Эзиклен лучше пить охлаждённым.
Можно использовать трубочку."""

TXT_HOW_TO_TAKE = """💊 Как принимать Эзиклен

Повторить для каждого флакона:

Каждая доза принимается одинаково.

1️⃣ Выпейте 500 мл приготовленного раствора за 30–60 минут.
2️⃣ После этого выпейте 1 литр прозрачной жидкости.
⚠️ Прозрачные жидкости:
Вода, черный чай/кофе (без молока), светлые соки без мякоти, газировка, бульоны и процеженные супы (без кусочков).

🚶 Во время подготовки рекомендуется больше двигаться.
🚫 Не уменьшайте объём жидкости.
🚫 Не храните приготовленный раствор.
🍽 После начала подготовки пищу больше не принимать.
🥗 Не голодать! Соблюдайте разрешённую диету.

💊 Метеоспазмил
• Накануне исследования — по 1 капсуле 2–3 раза в день за день до исследования.
• В день исследования — 1 капсула вместе с последними 500 мл Эзиклена."""

WEEKDAYS_RU = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
WEEKDAYS_SHORT = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

# Диапазон времени процедуры, которое можно выбрать кнопками
HOUR_START = 6
HOUR_END = 20

# ============ ТАБЛИЦА РАСПИСАНИЯ (строго по фото) ============
# Для каждого часа исследования: тип схемы и 4 временных интервала:
#   bottle1 (доза 1), liquid1 (жидкость 1), bottle2 (доза 2), liquid2 (жидкость 2)
# Схема "two_stage" — доза 1 принимается ВЕЧЕРОМ НАКАНУНЕ, доза 2 — УТРОМ в день исследования.
# Схема "one_stage" — обе дозы принимаются УТРОМ в день исследования.
#
# 06:00 и 07:00 дублируют строку для 08:00 (по просьбе пользователя).
# 20:00 дублирует строку для 19:00 (по просьбе пользователя).

SCHEDULE_TABLE = {
    # ---- Двухэтапная схема (исследование до 13:00) ----
    6:  {"type": "two_stage", "bottle1": "16:00-17:00", "liquid1": "17:00-18:00", "bottle2": "03:00-04:00", "liquid2": "04:00-05:00"},
    7:  {"type": "two_stage", "bottle1": "16:00-17:00", "liquid1": "17:00-18:00", "bottle2": "03:00-04:00", "liquid2": "04:00-05:00"},
    8:  {"type": "two_stage", "bottle1": "16:00-17:00", "liquid1": "17:00-18:00", "bottle2": "03:00-04:00", "liquid2": "04:00-05:00"},
    9:  {"type": "two_stage", "bottle1": "16:00-17:00", "liquid1": "17:00-18:00", "bottle2": "04:00-05:00", "liquid2": "05:00-06:00"},
    10: {"type": "two_stage", "bottle1": "16:00-17:00", "liquid1": "17:00-18:00", "bottle2": "05:00-06:00", "liquid2": "06:00-07:00"},
    11: {"type": "two_stage", "bottle1": "19:00-20:00", "liquid1": "20:00-21:00", "bottle2": "06:00-07:00", "liquid2": "07:00-08:00"},
    12: {"type": "two_stage", "bottle1": "19:00-20:00", "liquid1": "20:00-21:00", "bottle2": "07:00-08:00", "liquid2": "08:00-09:00"},
    13: {"type": "two_stage", "bottle1": "19:00-20:00", "liquid1": "20:00-21:00", "bottle2": "08:00-09:00", "liquid2": "09:00-10:00"},

    # ---- Одноэтапная схема (исследование с 14:00) ----
    14: {"type": "one_stage", "bottle1": "07:00-08:00", "liquid1": "08:00-09:00", "bottle2": "09:00-10:00", "liquid2": "10:00-11:00"},
    15: {"type": "one_stage", "bottle1": "08:00-09:00", "liquid1": "09:00-10:00", "bottle2": "10:00-11:00", "liquid2": "11:00-12:00"},
    16: {"type": "one_stage", "bottle1": "09:00-10:00", "liquid1": "10:00-11:00", "bottle2": "11:00-12:00", "liquid2": "12:00-13:00"},
    17: {"type": "one_stage", "bottle1": "10:00-11:00", "liquid1": "11:00-12:00", "bottle2": "12:00-13:00", "liquid2": "13:00-14:00"},
    18: {"type": "one_stage", "bottle1": "11:00-12:00", "liquid1": "12:00-13:00", "bottle2": "13:00-14:00", "liquid2": "14:00-15:00"},
    19: {"type": "one_stage", "bottle1": "12:00-13:00", "liquid1": "13:00-14:00", "bottle2": "14:00-15:00", "liquid2": "15:00-16:00"},
    20: {"type": "one_stage", "bottle1": "12:00-13:00", "liquid1": "13:00-14:00", "bottle2": "14:00-15:00", "liquid2": "15:00-16:00"},
}

# ============ ХРАНИЛИЩЕ ВРЕМЕННОГО ВЫБОРА ПОЛЬЗОВАТЕЛЯ ============
# user_id -> {"weekday": int, "hour": int}
user_calc_state = {}

# ============ КЛАВИАТУРЫ ============

def main_menu_kb():
    kb = types.InlineKeyboardMarkup(row_width=1)
    kb.add(
        types.InlineKeyboardButton("🕒 Схема подготовки", callback_data="calc_start"),
        types.InlineKeyboardButton("🥤 Как приготовить Эзиклен", callback_data="how_to_prepare"),
        types.InlineKeyboardButton("💊 Как принимать Эзиклен", callback_data="how_to_take"),
        types.InlineKeyboardButton("🍽 Рекомендации по питанию", callback_data="nutrition"),
    )
    return kb

def back_kb():
    kb = types.InlineKeyboardMarkup()
    kb.add(types.InlineKeyboardButton("⬅️ Назад в меню", callback_data="main_menu"))
    return kb

def weekday_kb():
    kb = types.InlineKeyboardMarkup(row_width=4)
    buttons = [types.InlineKeyboardButton(WEEKDAYS_SHORT[i], callback_data=f"day_{i}") for i in range(7)]
    kb.add(*buttons)
    kb.add(types.InlineKeyboardButton("⬅️ Назад в меню", callback_data="main_menu"))
    return kb

def hour_kb():
    kb = types.InlineKeyboardMarkup(row_width=4)
    buttons = [types.InlineKeyboardButton(f"{h:02d}:00", callback_data=f"hour_{h}") for h in range(HOUR_START, HOUR_END + 1)]
    kb.add(*buttons)
    kb.add(types.InlineKeyboardButton("⬅️ Назад в меню", callback_data="main_menu"))
    return kb


# ============ ЛОГИКА РАСЧЁТА ============

def next_date_for_weekday(target_weekday, today=None):
    today = today or datetime.now().date()
    delta = (target_weekday - today.weekday()) % 7
    delta = delta if delta != 0 else 7  # ближайший такой же день, но в будущем
    return today + timedelta(days=delta)

def build_result_text(exam_weekday_idx: int, exam_date, exam_hour: int):
    row = SCHEDULE_TABLE[exam_hour]
    weekday_name = WEEKDAYS_RU[exam_weekday_idx]
    exam_time_str = f"{exam_hour:02d}:00"
    date_str = exam_date.strftime('%d.%m')

    if row["type"] == "two_stage":
        day_label_1 = "🌙 Накануне исследования (день перед процедурой)"
    else:
        day_label_1 = "🌅 Утром в день исследования"

    return f"""✅ Схема подготовки

📅 Исследование
{weekday_name}, {date_str} {exam_time_str}

{day_label_1}
💊 1-й флакон: {row['bottle1']}
💧 Затем: {row['liquid1']} — 1 литр жидкости

🌅 День исследования
💊 2-й флакон: {row['bottle2']}
💧 Затем: {row['liquid2']} — 1 литр жидкости

💊 Метеоспазмил
✔️ Накануне — по 1 капсуле 2–3 раза в день за день до исследования
✔️ Утром — 1 капсула вместе с последними 500 мл Эзиклена"""

# ============ ХЕНДЛЕРЫ ============

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, TXT_MAIN_MENU, reply_markup=main_menu_kb())

@bot.callback_query_handler(func=lambda call: call.data == "main_menu")
def cb_main_menu(call):
    user_calc_state.pop(call.from_user.id, None)
    bot.edit_message_text(TXT_MAIN_MENU, call.message.chat.id, call.message.message_id, reply_markup=main_menu_kb())

@bot.callback_query_handler(func=lambda call: call.data == "nutrition")
def cb_nutrition(call):
    bot.edit_message_text(TXT_NUTRITION, call.message.chat.id, call.message.message_id, reply_markup=back_kb())

@bot.callback_query_handler(func=lambda call: call.data == "how_to_prepare")
def cb_prepare(call):
    bot.edit_message_text(TXT_HOW_TO_PREPARE, call.message.chat.id, call.message.message_id, reply_markup=back_kb())

@bot.callback_query_handler(func=lambda call: call.data == "how_to_take")
def cb_take(call):
    bot.edit_message_text(TXT_HOW_TO_TAKE, call.message.chat.id, call.message.message_id, reply_markup=back_kb())

@bot.callback_query_handler(func=lambda call: call.data == "calc_start")
def cb_calc_start(call):
    bot.edit_message_text(
        "📅 На какой день недели назначено исследование?\nВыберите кнопкой:",
        call.message.chat.id, call.message.message_id, reply_markup=weekday_kb()
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("day_"))
def cb_day_selected(call):
    weekday_idx = int(call.data.split("_")[1])
    user_calc_state[call.from_user.id] = {"weekday": weekday_idx}
    bot.edit_message_text(
        "⏰ Во сколько назначено исследование?\nВыберите час:",
        call.message.chat.id, call.message.message_id, reply_markup=hour_kb()
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("hour_"))
def cb_hour_selected(call):
    state = user_calc_state.get(call.from_user.id)
    if not state:
        bot.answer_callback_query(call.id, "Начните заново: нажмите «Схема подготовки» в меню.", show_alert=True)
        return
    hour = int(call.data.split("_")[1])
    exam_date = next_date_for_weekday(state["weekday"])

    result = build_result_text(state["weekday"], exam_date, hour)
    bot.edit_message_text(result, call.message.chat.id, call.message.message_id, reply_markup=back_kb())
    user_calc_state.pop(call.from_user.id, None)

# ============ ЗАПУСК ============

if __name__ == "__main__":
    print("Бот запускается...")

    bot.delete_webhook()

    print("Webhook удалён. Запускаем polling...")

    bot.infinity_polling()
