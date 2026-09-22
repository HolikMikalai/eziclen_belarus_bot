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

def calc_schedule(exam_dt: datetime):
    fmt = lambda dt: dt.strftime("%H:%M")
    return {
        "bottle1_start": fmt(exam_dt - timedelta(hours=17)),
        "bottle1_end":   fmt(exam_dt - timedelta(hours=16)),
        "liquid1_end":   fmt(exam_dt - timedelta(hours=15)),
        "bottle2_start": fmt(exam_dt - timedelta(hours=6)),
        "bottle2_end":   fmt(exam_dt - timedelta(hours=5)),
        "liquid2_end":   fmt(exam_dt - timedelta(hours=4)),
    }

def build_result_text(exam_dt: datetime):
    sched = calc_schedule(exam_dt)
    weekday_name = WEEKDAYS_RU[exam_dt.weekday()]
    return f"""✅ Схема подготовки

📅 Исследование
{weekday_name}, {exam_dt.strftime('%d.%m')} {exam_dt.strftime('%H:%M')}

🌙 В день накануне исследования
💊 1-й флакон: {sched['bottle1_start']}–{sched['bottle1_end']}
💧 Затем: {sched['bottle1_end']}–{sched['liquid1_end']} — 1 литр жидкости

🌅 День исследования
💊 2-й флакон: {sched['bottle2_start']}–{sched['bottle2_end']}
💧 Затем: {sched['bottle2_end']}–{sched['liquid2_end']} — 1 литр жидкости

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
    exam_dt = datetime(exam_date.year, exam_date.month, exam_date.day, hour, 0)

    result = build_result_text(exam_dt)
    bot.edit_message_text(result, call.message.chat.id, call.message.message_id, reply_markup=back_kb())
    user_calc_state.pop(call.from_user.id, None)

# ============ ЗАПУСК ============

if __name__ == "__main__":
    print("Бот запускается...")

    bot.delete_webhook()

    print("Webhook удалён. Запускаем polling...")

    bot.infinity_polling()
