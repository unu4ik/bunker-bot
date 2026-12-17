import telebot
from telebot import types
import random
import time
import threading

TOKEN = '9224879152:AAH2aw8k8vOt_8FWi-S0D3mjY4ozi8Xty5Y'
bot = telebot.TeleBot(TOKEN)

games = dict()
bot_status = dict()
user_settings = dict()

CATASTROPHES = list()
CATASTROPHES.append(("☢️ Ядерная война", "Радиация убивает всё живое. Воздух отравлен, вода непригодна."))
CATASTROPHES.append(("🦠 Смертельный вирус", "Пандемия уничтожила 99% населения. Вакцины нет."))
CATASTROPHES.append(("🧟 Зомби-апокалипсис", "Мертвецы восстали. Города захвачены."))
CATASTROPHES.append(("🌊 Всемирный потоп", "Ледники растаяли. Суша исчезла."))
CATASTROPHES.append(("☄️ Падение астероида", "Огненный шторм сжёг атмосферу."))
CATASTROPHES.append(("❄️ Ледниковый период", "Температура упала до -80°C. Всё замёрзло."))

BUNKERS = list()
BUNKERS.append({"name": "Бункер «Альфа-7»", "rooms": "Лазарет, столовая, склад, оранжерея, спальни.", "water": "Воды на 1 месяц (при 2 — 15 дней).", "food": "Еды на 1 месяц (при 2 — 15 дней)."})
BUNKERS.append({"name": "Убежище «Сталь»", "rooms": "Оружейная, кухня, лаборатория, казарма.", "water": "Воды на 20 дней (при 2 — 10 дней).", "food": "Еды на 15 дней (при 2 — 7 дней)."})
BUNKERS.append({"name": "Бункер «Ковчег»", "rooms": "Гидропоника, ферма, мастерская, склад.", "water": "Воды на 1 месяц.", "food": "Еды на 1 месяц."})

PROFESSIONS = list(["Врач", "Военный", "Инженер", "Психолог", "Учитель", "Повар", "Программист", "Охотник", "Электрик", "Сантехник", "Биолог", "Полицейский", "Стриптизёр"])
HEALTH = list(["Здоров", "Простуда", "Аллергия", "Хроническая болезнь", "Ранен", "Беременна", "Психическое расстройство", "Импотент", "Перекрут яичка"])
ITEMS = list(["Аптечка", "Пистолет", "Зажигалка", "Нож", "Фонарик", "Веревка", "Рация", "Бинты", "Консервы", "Топор", "Резиновый член", "Вагина", "Кошка", "Обезьяна", "Домашняя крыса", "Медицинское оборудование", "Упаковка семян", "Удобрения"])
AGES = list(["14 лет", "18 лет", "22 года", "27 лет", "35 лет", "42 года", "50 лет", "60 лет", "70 лет", "90 лет"])
GENDERS = list(["Мужчина", "Женщина"])
ORIENTATIONS = list(["Гетеросексуал", "Гомосексуал", "Бисексуал", "Асексуал", "Пансексуал"])
BIOLOGY = list(["Аллергия на пыльцу", "Аллергия на антибиотики", "Аллергия на шерсть", "Аллергия на лактозу", "Аллергия на пенициллин", "Аллергия на холод", "Аллергия на солнце", "Аллергия на пыль", "Аллергия на орехи", "Хронический бронхит", "Хроническая астма", "Сахарный диабет 1 типа", "Сахарный диабет 2 типа", "Хроническая гипертония", "Хроническая мигрень", "Хроническая бессонница", "Плохое зрение", "Крепкий иммунитет", "Быстрый метаболизм", "Повышенная выносливость"]) 
def is_bot_active(chat_id):
    return bot_status.get(chat_id, True)

@bot.message_handler(commands=['start'])
def start_cmd(message):
    if not is_bot_active(message.chat.id): return
    bot.reply_to(message, "👋 Привет! /game — меню, /myself — пол, /rules — правила, /cards — карты.")

@bot.message_handler(commands=['onn', 'off'])
def toggle_bot(message):
    chat_id = message.chat.id
    command = message.text[1:].lower()
    if command == 'off':
        bot_status[chat_id] = False
        bot.reply_to(message, "🔴 Бот выключен. Напиши /onn.")
    elif command == 'onn':
        bot_status[chat_id] = True
        bot.reply_to(message, "🟢 Бот включен!")

@bot.message_handler(commands=['rules'])
def rules_cmd(message):
    if not is_bot_active(message.chat.id): return
    bot.send_message(message.chat.id, "🕵️‍♂️ ПРАВИЛА\n\n1. Все присоединяются.\n2. Карты в ЛС.\n3. Обсуждение 2 мин.\n4. Голосование.\n5. Выживают 1 или 2.\n\n⚠️ Нельзя называть карты прямо!")



def cards_cmd(message):
    if not is_bot_active(message.chat.id): return
    bot.send_message(message.chat.id, "📋 ВОЗМОЖНЫЕ КАРТЫ")
    bot.send_message(message.chat.id, "Профессии: " + ", ".join(PROFESSIONS))
    bot.send_message(message.chat.id, "Здоровье: " + ", ".join(HEALTH))
    bot.send_message(message.chat.id, "Багаж: " + ", ".join(ITEMS))
    bot.send_message(message.chat.id, "Возраст: " + ", ".join(AGES))
    bot.send_message(message.chat.id, "Пол: " + ", ".join(GENDERS))
    bot.send_message(message.chat.id, "Ориентация: " + ", ".join(ORIENTATIONS))
    bot.send_message(message.chat.id, "Биология: " + ", ".join(BIOLOGY))
    bot.send_message(message.chat.id, "Хобби: " + ", ".join(HOBBY))
    bot.send_message(message.chat.id, "Факты: " + ", ".join(FACTS))


def cards_cmd(message):
    if not is_bot_active(message.chat.id): return
    msg = "📋 ВОЗМОЖНЫЕ КАРТЫ"

    bot.send_message(message.chat.id, "Профессии: " + ", ".join(PROFESSIONS))

    bot.send_message(message.chat.id, "Здоровье: " + ", ".join(HEALTH))

    bot.send_message(message.chat.id, "Багаж: " + ", ".join(ITEMS))

    bot.send_message(message.chat.id, "Возраст: " + ", ".join(AGES))

    bot.send_message(message.chat.id, "Пол: " + ", ".join(GENDERS))

    bot.send_message(message.chat.id, "Ориентация: " + ", ".join(ORIENTATIONS))

    bot.send_message(message.chat.id, "Биология: " + ", ".join(BIOLOGY))

    bot.send_message(message.chat.id, "Хобби: " + ", ".join(HOBBY))

    bot.send_message(message.chat.id, "Факты: " + ", ".join(FACTS))
    bot.send_message(message.chat.id, msg)


def cards_cmd(message):
    if not is_bot_active(message.chat.id): return
    text = "📋 ВОЗМОЖНЫЕ КАРТЫ\n\n"
    bot.send_message(message.chat.id, "Профессии: " + ", ".join(PROFESSIONS))
    bot.send_message(message.chat.id, "Здоровье: " + ", ".join(HEALTH))
    bot.send_message(message.chat.id, "Багаж: " + ", ".join(ITEMS))
    bot.send_message(message.chat.id, "Возраст: " + ", ".join(AGES))
    bot.send_message(message.chat.id, "Пол: " + ", ".join(GENDERS))
    bot.send_message(message.chat.id, "Ориентация: " + ", ".join(ORIENTATIONS))
    bot.send_message(message.chat.id, "Биология: " + ", ".join(BIOLOGY))
    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=['myself'])
def myself_cmd(message):
    if not is_bot_active(message.chat.id): return
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("👨 Мужчина", callback_data="set_gender_Мужчина"), types.InlineKeyboardButton("👩 Женщина", callback_data="set_gender_Женщина"))
    bot.send_message(message.chat.id, "⚧ Укажите ваш пол:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("set_gender_"))
def set_gender(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    gender = call.data.split("_")[-1]
    user_settings[call.from_user.id] = {"gender": gender}
    bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=f"✅ Пол сохранён: {gender}")





def profile_cmd(message):
    if not is_bot_active(message.chat.id): return
    user_id = str(message.from_user.id)
    name = message.from_user.first_name
    gender = user_settings.get(message.from_user.id, {}).get('gender', 'не указан')
    stats = load_stats()
    if user_id not in stats:
        stats[user_id] = {'name': name, 'games': 0, 'wins': 0}
        save_stats(stats)
    u = stats[user_id]
    bot.send_message(message.chat.id, "👤 ПРОФИЛЬ")
    bot.send_message(message.chat.id, "Имя: " + name)
    bot.send_message(message.chat.id, "ID: " + user_id)
    bot.send_message(message.chat.id, "Пол: " + gender)
    bot.send_message(message.chat.id, "🎮 Игр: " + str(u['games']))
    bot.send_message(message.chat.id, "🏆 Побед: " + str(u['wins']))


@bot.message_handler(commands=['game'])
def game_menu(message):
    if not is_bot_active(message.chat.id): return
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("☢️ Начать игру", callback_data="start_bunker"))
    markup.add(types.InlineKeyboardButton("⚙️ Настройки", callback_data="game_settings"), types.InlineKeyboardButton("📖 Правила", callback_data="show_rules"))
    markup.add(types.InlineKeyboardButton("👤 Профиль", callback_data="show_profile"), types.InlineKeyboardButton("📋 Карты", callback_data="show_cards"))
    bot.send_message(message.chat.id, "🎮 Меню:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "show_rules")
def show_rules_btn(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    rules_cmd(call.message)

@bot.callback_query_handler(func=lambda call: call.data == "show_cards")
def show_cards_btn(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    cards_cmd(call.message)

@bot.callback_query_handler(func=lambda call: call.data == "show_profile")
def show_profile_btn(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    user_id = call.from_user.id
    name = call.from_user.first_name
    gender = user_settings.get(user_id, {}).get("gender", "не указан")
    bot.send_message(call.message.chat.id, f"👤 ПРОФИЛЬ\nИмя: {name}\nID: {user_id}\nПол: {gender}")
@bot.callback_query_handler(func=lambda call: call.data == "game_settings")
def game_settings(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    surv = games.get(chat_id, {}).get("survivors", 1)
    need = games.get(chat_id, {}).get("players_needed", 3)
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("1️⃣ Выживший", callback_data="set_survivors_1"), types.InlineKeyboardButton("2️⃣ Двое", callback_data="set_survivors_2"))
    markup.add(types.InlineKeyboardButton("3️⃣ Игрока", callback_data="set_players_3"), types.InlineKeyboardButton("4️⃣ Игрока", callback_data="set_players_4"))
    bot.send_message(chat_id, f"⚙️ Настройки\nВыживших: {surv}\nИгроков нужно: {need}", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("set_survivors_"))
def set_survivors(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    num = int(call.data.split("_")[-1])
    if chat_id in games: games[chat_id]["survivors"] = num
    else: games[chat_id] = {"survivors": num}
    bot.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"✅ Выживших: {num}")

@bot.callback_query_handler(func=lambda call: call.data.startswith("set_players_"))
def set_players(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    num = int(call.data.split("_")[-1])
    if chat_id in games: games[chat_id]["players_needed"] = num
    else: games[chat_id] = {"players_needed": num}
    bot.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=f"✅ Игроков нужно: {num}")

@bot.callback_query_handler(func=lambda call: call.data == "start_bunker")
def start_bunker_btn(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    catastrophe = random.choice(CATASTROPHES)
    bunker = random.choice(BUNKERS)
    surv = games.get(chat_id, {}).get("survivors", 1)
    need = games.get(chat_id, {}).get("players_needed", 3)
    games[chat_id] = {"players": list(), "state": "waiting", "catastrophe": catastrophe[0], "catastrophe_desc": catastrophe[1], "bunker": bunker, "votes": dict(), "revealed": dict(), "survivors": surv, "players_needed": need}
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("✅ Присоединиться", callback_data="bunker_join"), types.InlineKeyboardButton("❌ Отменить", callback_data="bunker_cancel"))
    bot.send_message(chat_id, f"☢️ Бункер\n\n🌍 {catastrophe[0]}\n_{catastrophe[1]}_\n\n🏠 {bunker['name']}\n🚪 {bunker['rooms']}\n💧 {bunker['water']}\n🍖 {bunker['food']}\n\n👥 Выживших: {surv}\nИгроков нужно: {need}", reply_markup=markup, parse_mode='Markdown')

@bot.callback_query_handler(func=lambda call: call.data == "bunker_cancel")
def cancel_bunker(call):
    if not is_bot_active(call.message.chat.id): return
    chat_id = call.message.chat.id
    if chat_id in games:
        del games[chat_id]
        bot.answer_callback_query(call.id, "Отменено.")
        bot.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text="🛑 Набор отменён.")

@bot.callback_query_handler(func=lambda call: call.data == "bunker_join")
def join_bunker(call):
    if not is_bot_active(call.message.chat.id): return
    chat_id = call.message.chat.id
    user_id = call.from_user.id
    username = call.from_user.username or call.from_user.first_name
    if chat_id not in games: return
    game = games[chat_id]
    if game["state"] != "waiting": return
    need = game.get("players_needed", 3)
    if len(game["players"]) >= need:
        bot.answer_callback_query(call.id, "Уже максимум игроков!", show_alert=True); return
    for p in game["players"]:
        if p["id"] == user_id:
            bot.answer_callback_query(call.id, "Ты уже в игре!", show_alert=True); return
    game["players"].append({"id": user_id, "name": username})
    bot.answer_callback_query(call.id, f"В игре ({len(game['players'])}/{need})")
    players_text = "".join([f"{i+1}. {p['name']}\n" for i, p in enumerate(game["players"])])
    new_text = f"☢️ Бункер\n\n🌍 {game['catastrophe']}\n🏠 {game['bunker']['name']}\n\n👥 В игре ({len(game['players'])}/{need}):\n{players_text}"
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("✅ Присоединиться", callback_data="bunker_join"), types.InlineKeyboardButton("❌ Отменить", callback_data="bunker_cancel"))
    try: bot.edit_message_text(chat_id=chat_id, message_id=call.message.message_id, text=new_text, reply_markup=markup)
    except: pass
    if len(game["players"]) == need:
        bot.edit_message_reply_markup(chat_id, call.message.message_id, reply_markup=None)
        start_bunker_game(chat_id)
def start_bunker_game(chat_id):
    if not is_bot_active(chat_id): return
    stats = load_stats()
    for p in games[chat_id]['players']:
        uid = str(p['id'])
        if uid not in stats: stats[uid] = {'name': p['name'], 'games': 0, 'wins': 0}
        stats[uid]['games'] += 1
    save_stats(stats)
    game = games[chat_id]
    game["state"] = "discussion"
    for player in game["players"]:
        player["profession"] = random.choice(PROFESSIONS)
        player["health"] = random.choice(HEALTH)
        player["item"] = random.choice(ITEMS)
        player["age"] = random.choice(AGES)
        player["gender"] = random.choice(GENDERS)
        player["orientation"] = random.choice(ORIENTATIONS)
        player["biology"] = random.choice(BIOLOGY)
        player["hobby"] = random.choice(HOBBY)
        player["fact"] = random.choice(FACTS)
        game["revealed"][player["id"]] = list()
        text = (f"☢️ ТВОИ КАРТЫ\n\n🌍 {game['catastrophe']}\n🏠 {game['bunker']['name']}\n\n"
                f"👤 Профессия: {player['profession']}\n❤️ Здоровье: {player['health']}\n🎒 Багаж: {player['item']}\n"
                f"🎂 Возраст: {player['age']}\n⚧ Пол: {player['gender']}\n🌈 Ориентация: {player['orientation']}\n🧬 Биология: {player['biology']}\n\n👥 Выживших: {game['survivors']}\n🗣 Обсуждайте голосом.")
        try: bot.send_message(player["id"], text)
        except: bot.send_message(chat_id, f"⚠️ {player['name']}, напиши /start в ЛС!")
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(types.InlineKeyboardButton("🎴 Раскрыть карту", callback_data="bunker_reveal_menu"))
    markup.add(types.InlineKeyboardButton("🗣 Начать обсуждение", callback_data="bunker_start_discussion"))
    bot.send_message(chat_id, "🎭 Игра началась! Карты в ЛС.", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "bunker_reveal_menu")
def bunker_reveal_menu(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    if chat_id not in games: return
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("👤 Профессия", callback_data="bunker_reveal_profession"), types.InlineKeyboardButton("❤️ Здоровье", callback_data="bunker_reveal_health"))
    markup.add(types.InlineKeyboardButton("🎒 Багаж", callback_data="bunker_reveal_item"), types.InlineKeyboardButton("🎂 Возраст", callback_data="bunker_reveal_age"))
    markup.add(types.InlineKeyboardButton("⚧ Пол", callback_data="bunker_reveal_gender"), types.InlineKeyboardButton("🌈 Ориентация", callback_data="bunker_reveal_orientation"))
    markup.add(types.InlineKeyboardButton("🧬 Биология", callback_data="bunker_reveal_biology"))
    bot.send_message(chat_id, "🎴 Что раскрыть?", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("bunker_reveal_"))
def bunker_reveal(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    user_id = call.from_user.id
    reveal_type = call.data.split("_")[-1]
    if chat_id not in games: return
    game = games[chat_id]
    player = next((p for p in game["players"] if p["id"] == user_id), None)
    if not player: return
    if reveal_type in game["revealed"][user_id]:
        bot.answer_callback_query(call.id, "Уже раскрыто!", show_alert=True); return
    if reveal_type == "profession": value, label = player["profession"], "👤 Профессия"
    elif reveal_type == "health": value, label = player["health"], "❤️ Здоровье"
    elif reveal_type == "item": value, label = player["item"], "🎒 Багаж"
    elif reveal_type == "age": value, label = player["age"], "🎂 Возраст"
    elif reveal_type == "gender": value, label = player["gender"], "⚧ Пол"
    elif reveal_type == "orientation": value, label = player["orientation"], "🌈 Ориентация"
    elif reveal_type == "biology": value, label = player["biology"], "🧬 Биология"
    else: return
    game["revealed"][user_id].append(reveal_type)
    bot.send_message(chat_id, f"🎴 {player['name']} раскрывает:\n{label}: {value}")

@bot.callback_query_handler(func=lambda call: call.data == "bunker_start_discussion")
def bunker_start_discussion(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    if chat_id not in games: return
    games[chat_id]["state"] = "discussion"
    bot.send_message(chat_id, "🗣 Обсуждение 2 минуты!", reply_markup=types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("🗳 К голосованию", callback_data="bunker_start_vote")))
    t = threading.Timer(120.0, bunker_voting_time, args=(chat_id,)); t.start()

def bunker_voting_time(chat_id):
    if chat_id in games and games[chat_id]["state"] == "discussion":
        start_bunker_vote(chat_id)

@bot.callback_query_handler(func=lambda call: call.data == "bunker_start_vote")
def bunker_start_vote(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    start_bunker_vote(call.message.chat.id)

def start_bunker_vote(chat_id):
    if chat_id not in games: return
    game = games[chat_id]
    if game["state"] != "discussion": return
    game["state"] = "voting"
    game["votes"] = dict()
    markup = types.InlineKeyboardMarkup(row_width=1)
    for p in game["players"]:
        markup.add(types.InlineKeyboardButton(p["name"], callback_data=f"bunker_vote_{p['id']}"))
    bot.send_message(chat_id, "🗳 Голосование: Кого выгнать?", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("bunker_vote_"))
def handle_bunker_vote(call):
    if not is_bot_active(call.message.chat.id): return
    chat_id = call.message.chat.id
    if chat_id not in games: return
    game = games[chat_id]
    if game["state"] != "voting": return
    voter_id = call.from_user.id
    voted_id = int(call.data.split("_")[-1])
    if voter_id in game["votes"]:
        bot.answer_callback_query(call.id, "Уже голосовал!"); return
    game["votes"][voter_id] = voted_id
    bot.answer_callback_query(call.id, "Голос принят!")
    if len(game["votes"]) == len(game["players"]):
        finish_bunker_vote(chat_id)

def finish_bunker_vote(chat_id):
    game = games[chat_id]
    game["state"] = "finished"
    vote_counts = dict()
    for target in game["votes"].values():
        vote_counts[target] = vote_counts.get(target, 0) + 1
    max_votes = 0
    accused_id = None
    for target, count in vote_counts.items():
        if count > max_votes:
            max_votes = count; accused_id = target
    accused_name = next((p["name"] for p in game["players"] if p["id"] == accused_id), "Неизвестно")
    bot.send_message(chat_id, f"🗳 Итоги: изгнан(а) {accused_name}.\n🏆 Игра окончена!\n🔄 /game")
    del games[chat_id]

print("Бот «Бункер» запущен! Ждём /game...")
bot.infinity_polling()
def start_bunker_game(chat_id):
    if not is_bot_active(chat_id): return
    stats = load_stats()
    for p in games[chat_id]['players']:
        uid = str(p['id'])
        if uid not in stats: stats[uid] = {'name': p['name'], 'games': 0, 'wins': 0}
        stats[uid]['games'] += 1
    save_stats(stats)
    game = games[chat_id]
    game["state"] = "discussion"
    for player in game["players"]:
        player["profession"] = random.choice(PROFESSIONS)
        player["health"] = random.choice(HEALTH)
        player["item"] = random.choice(ITEMS)
        player["age"] = random.choice(AGES)
        player["gender"] = random.choice(GENDERS)
        player["orientation"] = random.choice(ORIENTATIONS)
        player["biology"] = random.choice(BIOLOGY)
        player["hobby"] = random.choice(HOBBY)
        player["fact"] = random.choice(FACTS)
        game["revealed"][player["id"]] = list()
        text = (f"☢️ ТВОИ КАРТЫ\n\n🌍 {game['catastrophe']}\n🏠 {game['bunker']['name']}\n\n"
                f"👤 Профессия: {player['profession']}\n❤️ Здоровье: {player['health']}\n🎒 Багаж: {player['item']}\n"
                f"🎂 Возраст: {player['age']}\n⚧ Пол: {player['gender']}\n🌈 Ориентация: {player['orientation']}\n🧬 Биология: {player['biology']}\n\n👥 Выживших: {game['survivors']}\n🗣 Обсуждайте голосом.")
        try: bot.send_message(player["id"], text)
        except: bot.send_message(chat_id, f"⚠️ {player['name']}, напиши /start в ЛС!")
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(types.InlineKeyboardButton("🎴 Раскрыть карту", callback_data="bunker_reveal_menu"))
    markup.add(types.InlineKeyboardButton("🗣 Начать обсуждение", callback_data="bunker_start_discussion"))
    bot.send_message(chat_id, "🎭 Игра началась! Карты в ЛС.", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "bunker_reveal_menu")
def bunker_reveal_menu(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    if chat_id not in games: return
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(types.InlineKeyboardButton("👤 Профессия", callback_data="bunker_reveal_profession"), types.InlineKeyboardButton("❤️ Здоровье", callback_data="bunker_reveal_health"))
    markup.add(types.InlineKeyboardButton("🎒 Багаж", callback_data="bunker_reveal_item"), types.InlineKeyboardButton("🎂 Возраст", callback_data="bunker_reveal_age"))
    markup.add(types.InlineKeyboardButton("⚧ Пол", callback_data="bunker_reveal_gender"), types.InlineKeyboardButton("🌈 Ориентация", callback_data="bunker_reveal_orientation"))
    markup.add(types.InlineKeyboardButton("🧬 Биология", callback_data="bunker_reveal_biology"))
    bot.send_message(chat_id, "🎴 Что раскрыть?", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("bunker_reveal_"))
def bunker_reveal(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    user_id = call.from_user.id
    reveal_type = call.data.split("_")[-1]
    if chat_id not in games: return
    game = games[chat_id]
    player = next((p for p in game["players"] if p["id"] == user_id), None)
    if not player: return
    if reveal_type in game["revealed"][user_id]:
        bot.answer_callback_query(call.id, "Уже раскрыто!", show_alert=True); return
    if reveal_type == "profession": value, label = player["profession"], "👤 Профессия"
    elif reveal_type == "health": value, label = player["health"], "❤️ Здоровье"
    elif reveal_type == "item": value, label = player["item"], "🎒 Багаж"
    elif reveal_type == "age": value, label = player["age"], "🎂 Возраст"
    elif reveal_type == "gender": value, label = player["gender"], "⚧ Пол"
    elif reveal_type == "orientation": value, label = player["orientation"], "🌈 Ориентация"
    elif reveal_type == "biology": value, label = player["biology"], "🧬 Биология"
    else: return
    game["revealed"][user_id].append(reveal_type)
    bot.send_message(chat_id, f"🎴 {player['name']} раскрывает:\n{label}: {value}")

@bot.callback_query_handler(func=lambda call: call.data == "bunker_start_discussion")
def bunker_start_discussion(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    chat_id = call.message.chat.id
    if chat_id not in games: return
    games[chat_id]["state"] = "discussion"
    bot.send_message(chat_id, "🗣 Обсуждение 2 минуты!", reply_markup=types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("🗳 К голосованию", callback_data="bunker_start_vote")))
    t = threading.Timer(120.0, bunker_voting_time, args=(chat_id,)); t.start()

def bunker_voting_time(chat_id):
    if chat_id in games and games[chat_id]["state"] == "discussion":
        start_bunker_vote(chat_id)

@bot.callback_query_handler(func=lambda call: call.data == "bunker_start_vote")
def bunker_start_vote(call):
    if not is_bot_active(call.message.chat.id): return
    bot.answer_callback_query(call.id)
    start_bunker_vote(call.message.chat.id)

def start_bunker_vote(chat_id):
    if chat_id not in games: return
    game = games[chat_id]
    if game["state"] != "discussion": return
    game["state"] = "voting"
    game["votes"] = dict()
    markup = types.InlineKeyboardMarkup(row_width=1)
    for p in game["players"]:
        markup.add(types.InlineKeyboardButton(p["name"], callback_data=f"bunker_vote_{p['id']}"))
    bot.send_message(chat_id, "🗳 Голосование: Кого выгнать?", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("bunker_vote_"))
def handle_bunker_vote(call):
    if not is_bot_active(call.message.chat.id): return
    chat_id = call.message.chat.id
    if chat_id not in games: return
    game = games[chat_id]
    if game["state"] != "voting": return
    voter_id = call.from_user.id
    voted_id = int(call.data.split("_")[-1])
    if voter_id in game["votes"]:
        bot.answer_callback_query(call.id, "Уже голосовал!"); return
    game["votes"][voter_id] = voted_id
    bot.answer_callback_query(call.id, "Голос принят!")
    if len(game["votes"]) == len(game["players"]):
        finish_bunker_vote(chat_id)

def finish_bunker_vote(chat_id):
    game = games[chat_id]
    game["state"] = "finished"
    vote_counts = dict()
    for target in game["votes"].values():
        vote_counts[target] = vote_counts.get(target, 0) + 1
    max_votes = 0
    accused_id = None
    for target, count in vote_counts.items():
        if count > max_votes:
            max_votes = count; accused_id = target
    accused_name = next((p["name"] for p in game["players"] if p["id"] == accused_id), "Неизвестно")
    bot.send_message(chat_id, f"🗳 Итоги: изгнан(а) {accused_name}.\n🏆 Игра окончена!\n🔄 /game")
    del games[chat_id]

print("Бот «Бункер» запущен! Ждём /game...")
bot.infinity_polling()

# ==========================================
# ПАТЧ: НОВЫЕ КАРТЫ
# ==========================================
HOBBY = list([
    "Выращивание растений",
    "Любовь к дрочке",
    "Лазить по скалам",
    "Любит красть лампы накаливания"
])

FACTS = list([
    "Периодически ест землю из цветочных горшков, чтобы «слиться с матерью-природой»",
    "Вампиризм: получает удовольствие от высасывания крови",
    "Дендрофилия"
])

# Добавляем в существующие списки
BIOLOGY.append("Маленький член")
ITEMS.append("Презервативы")

# ==========================================
# ПАТЧ: СТАТИСТИКА
# ==========================================
import json
import os
STATS_FILE = os.path.expanduser('~/stats.json')

def load_stats():
    if os.path.exists(STATS_FILE):
        try:
            with open(STATS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return dict()
    return dict()

def save_stats(stats):
    with open(STATS_FILE, 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=4)

def cards_cmd(message):
    if not is_bot_active(message.chat.id): return
    bot.send_message(message.chat.id, "📋 ВОЗМОЖНЫЕ КАРТЫ")
    bot.send_message(message.chat.id, "Профессии: " + ", ".join(PROFESSIONS))
    bot.send_message(message.chat.id, "Здоровье: " + ", ".join(HEALTH))
    bot.send_message(message.chat.id, "Багаж: " + ", ".join(ITEMS))
    bot.send_message(message.chat.id, "Возраст: " + ", ".join(AGES))
    bot.send_message(message.chat.id, "Пол: " + ", ".join(GENDERS))
    bot.send_message(message.chat.id, "Ориентация: " + ", ".join(ORIENTATIONS))
    bot.send_message(message.chat.id, "Биология: " + ", ".join(BIOLOGY))
    bot.send_message(message.chat.id, "Хобби: " + ", ".join(HOBBY))
    bot.send_message(message.chat.id, "Факты: " + ", ".join(FACTS))

def profile_cmd(message):
    if not is_bot_active(message.chat.id): return
    user_id = str(message.from_user.id)
    name = message.from_user.first_name
    gender = user_settings.get(message.from_user.id, {}).get('gender', 'не указан')
    stats = load_stats()
    if user_id not in stats:
        stats[user_id] = {'name': name, 'games': 0, 'wins': 0}
        save_stats(stats)
    u = stats[user_id]
    bot.send_message(message.chat.id, "👤 ПРОФИЛЬ")
    bot.send_message(message.chat.id, "Имя: " + name)
    bot.send_message(message.chat.id, "ID: " + user_id)
    bot.send_message(message.chat.id, "Пол: " + gender)
    bot.send_message(message.chat.id, "🎮 Игр: " + str(u['games']))
    bot.send_message(message.chat.id, "🏆 Побед: " + str(u['wins']))

def cards_cmd(message):
    if not is_bot_active(message.chat.id): return
    bot.send_message(message.chat.id, "📋 ВОЗМОЖНЫЕ КАРТЫ")
    bot.send_message(message.chat.id, "Профессии: " + ", ".join(PROFESSIONS))
    bot.send_message(message.chat.id, "Здоровье: " + ", ".join(HEALTH))
    bot.send_message(message.chat.id, "Багаж: " + ", ".join(ITEMS))
    bot.send_message(message.chat.id, "Возраст: " + ", ".join(AGES))
    bot.send_message(message.chat.id, "Пол: " + ", ".join(GENDERS))
    bot.send_message(message.chat.id, "Ориентация: " + ", ".join(ORIENTATIONS))
    bot.send_message(message.chat.id, "Биология: " + ", ".join(BIOLOGY))
    bot.send_message(message.chat.id, "Хобби: " + ", ".join(HOBBY))
    bot.send_message(message.chat.id, "Факты: " + ", ".join(FACTS))


def cards_cmd(message):
    if not is_bot_active(message.chat.id): return
    parts = list()
    parts.append("📋 ВОЗМОЖНЫЕ КАРТЫ")
    parts.append("👤 Профессии: " + ", ".join(PROFESSIONS))
    parts.append("❤️ Здоровье: " + ", ".join(HEALTH))
    parts.append("🎒 Багаж: " + ", ".join(ITEMS))
    parts.append("🎂 Возраст: " + ", ".join(AGES))
    parts.append("⚧ Пол: " + ", ".join(GENDERS))
    parts.append("🌈 Ориентация: " + ", ".join(ORIENTATIONS))
    parts.append("🧬 Биология: " + ", ".join(BIOLOGY))
    parts.append("🎯 Хобби: " + ", ".join(HOBBY))
    parts.append("📌 Факты: " + ", ".join(FACTS))
    bot.send_message(message.chat.id, chr(10).join(parts))

def profile_cmd(message):
    if not is_bot_active(message.chat.id): return
    user_id = str(message.from_user.id)
    name = message.from_user.first_name
    gender = user_settings.get(message.from_user.id, {}).get('gender', 'не указан')
    stats = load_stats()
    if user_id not in stats:
        stats[user_id] = {'name': name, 'games': 0, 'wins': 0}
        save_stats(stats)
    u = stats[user_id]
    parts = list()
    parts.append("👤 ПРОФИЛЬ")
    parts.append("Имя: " + name)
    parts.append("ID: " + user_id)
    parts.append("Пол: " + gender)
    parts.append("🎮 Игр: " + str(u['games']))
    parts.append("🏆 Побед: " + str(u['wins']))
    bot.send_message(message.chat.id, chr(10).join(parts))

@bot.message_handler(commands=['cards'])
def cards_cmd(message):
    if not is_bot_active(message.chat.id): return
    parts = list()
    parts.append('📋 ВОЗМОЖНЫЕ КАРТЫ')
    parts.append('👤 Профессии: ' + ', '.join(PROFESSIONS))
    parts.append('❤️ Здоровье: ' + ', '.join(HEALTH))
    parts.append('🎒 Багаж: ' + ', '.join(ITEMS))
    parts.append('🎂 Возраст: ' + ', '.join(AGES))
    parts.append('⚧ Пол: ' + ', '.join(GENDERS))
    parts.append('🌈 Ориентация: ' + ', '.join(ORIENTATIONS))
    parts.append('🧬 Биология: ' + ', '.join(BIOLOGY))
    parts.append('🎯 Хобби: ' + ', '.join(HOBBY))
    parts.append('📌 Факты: ' + ', '.join(FACTS))
    bot.send_message(message.chat.id, chr(10).join(parts))

@bot.message_handler(commands=['profile'])
def profile_cmd(message):
    if not is_bot_active(message.chat.id): return
    user_id = str(message.from_user.id)
    name = message.from_user.first_name
    gender = user_settings.get(message.from_user.id, {}).get('gender', 'не указан')
    stats = load_stats()
    if user_id not in stats:
        stats[user_id] = {'name': name, 'games': 0, 'wins': 0}
        save_stats(stats)
    u = stats[user_id]
    parts = list()
    parts.append('👤 ПРОФИЛЬ')
    parts.append('Имя: ' + name)
    parts.append('ID: ' + user_id)
    parts.append('Пол: ' + gender)
    parts.append('🎮 Игр: ' + str(u['games']))
    parts.append('🏆 Побед: ' + str(u['wins']))
    bot.send_message(message.chat.id, chr(10).join(parts))
