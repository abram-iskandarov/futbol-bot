[20.05.2026 15:36] Abram: import telebot
import random
import os

TELEGRAM_TOKEN = "bu yerga futbol bot tokeningizni yozing"

bot = telebot.TeleBot(TELEGRAM_TOKEN)

games = {}

def create_game(chat_id, player1, player2):
    games[chat_id] = {
        "player1": player1,
        "player2": player2,
        "score1": 0,
        "score2": 0,
        "minute": 0,
        "active": True
    }

def game_menu():
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("⚽ Hujum", "🛡️ Mudofaa")
    markup.row("🏃 Sprint", "🎯 Penalti")
    markup.row("📊 Hisobni ko'r", "🚩 O'yinni tugatish")
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "⚽ Futbol o'yiniga xush kelibsiz!\n\n/yangi - Yangi o'yin boshlash\n/qoidalar - O'yin qoidalari")

@bot.message_handler(commands=['qoidalar'])
def qoidalar(message):
    bot.reply_to(message, """⚽ O'yin qoidalari:

1. /yangi buyrug'i bilan o'yin boshlang
2. Har bir harakat uchun tugma bosing
3. ⚽ Hujum - gol urish imkoniyati
4. 🛡️ Mudofaa - raqib golini to'sish
5. 🏃 Sprint - tez hujum
6. 🎯 Penalti - penalti urish
7. 90 daqiqadan so'ng o'yin tugaydi
8. Ko'p gol urgan yutadi!""")

@bot.message_handler(commands=['yangi'])
def yangi_oyun(message):
    chat_id = message.chat.id
    player1 = message.from_user.first_name
    create_game(chat_id, player1, "🤖 Bot")
    bot.reply_to(message, f"⚽ Yangi o'yin boshlandi!\n\n👤 {player1} vs 🤖 Bot\n\nHarakat tanlang 👇", reply_markup=game_menu())

@bot.message_handler(func=lambda m: m.text == "⚽ Hujum")
def hujum(message):
    chat_id = message.chat.id
    if chat_id not in games or not games[chat_id]["active"]:
        bot.reply_to(message, "O'yin yo'q! /yangi bilan boshlang")
        return
    
    game = games[chat_id]
    game["minute"] += 10
    
    natija = random.randint(1, 10)
    if natija >= 6:
        game["score1"] += 1
        bot.reply_to(message, f"⚽ GOL! {game['player1']} gol urdi!\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())
    else:
        bot_natija = random.randint(1, 10)
        if bot_natija >= 7:
            game["score2"] += 1
            bot.reply_to(message, f"😔 Hujum ishlamadi! Bot qayta hujum qildi va gol urdi!\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())
        else:
            bot.reply_to(message, f"😤 Hujum bloklanди!\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())
    
    if game["minute"] >= 90:
        tugat(message)

@bot.message_handler(func=lambda m: m.text == "🛡️ Mudofaa")
def mudofaa(message):
    chat_id = message.chat.id
    if chat_id not in games or not games[chat_id]["active"]:
        bot.reply_to(message, "O'yin yo'q! /yangi bilan boshlang")
        return
    
    game = games[chat_id]
    game["minute"] += 5
    
    natija = random.randint(1, 10)
    if natija >= 5:
        bot.reply_to(message, f"🛡️ Mudofaa zo'r! Raqib hujumini to'sdingiz!\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())
    else:
        game["score2"] += 1
        bot.reply_to(message, f"😔 Mudofaa yordam bermadi! Bot gol urdi!\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())
    
    if game["minute"] >= 90:
        tugat(message)

@bot.message_handler(func=lambda m: m.text == "🏃 Sprint")
def sprint(message):
    chat_id = message.chat.id
    if chat_id not in games or not games[chat_id]["active"]:
        bot.reply_to(message, "O'yin yo'q! /yangi bilan boshlang")
        return
    
    game = games[chat_id]
    game["minute"] += 15
    
    natija = random.randint(1, 10)
[20.05.2026 15:36] Abram: if natija >= 4:
        game["score1"] += 1
        bot.reply_to(message, f"🏃💨 SPRINT GOL! Tez hujum muvaffaqiyatli!\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())
    else:
        game["score2"] += 1
        bot.reply_to(message, f"😔 Sprint ishlamadi, bot kontrataqa qildi!\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())
    
    if game["minute"] >= 90:
        tugat(message)

@bot.message_handler(func=lambda m: m.text == "🎯 Penalti")
def penalti(message):
    chat_id = message.chat.id
    if chat_id not in games or not games[chat_id]["active"]:
        bot.reply_to(message, "O'yin yo'q! /yangi bilan boshlang")
        return
    
    game = games[chat_id]
    game["minute"] += 5
    
    natija = random.randint(1, 10)
    if natija >= 4:
        game["score1"] += 1
        bot.reply_to(message, f"🎯 PENALTI GOL! Zo'r urish!\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())
    else:
        bot.reply_to(message, f"🧤 Penalti to'sildi!\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())
    
    if game["minute"] >= 90:
        tugat(message)

@bot.message_handler(func=lambda m: m.text == "📊 Hisobni ko'r")
def hisob(message):
    chat_id = message.chat.id
    if chat_id not in games:
        bot.reply_to(message, "O'yin yo'q! /yangi bilan boshlang")
        return
    game = games[chat_id]
    bot.reply_to(message, f"📊 Hozirgi hisob:\n\n{game['minute']}' | {game['player1']} {game['score1']} - {game['score2']} Bot 🤖", reply_markup=game_menu())

@bot.message_handler(func=lambda m: m.text == "🚩 O'yinni tugatish")
def tugat(message):
    chat_id = message.chat.id
    if chat_id not in games:
        bot.reply_to(message, "O'yin yo'q!")
        return
    
    game = games[chat_id]
    game["active"] = False
    
    if game["score1"] > game["score2"]:
        natija = f"🏆 {game['player1']} yutdi!"
    elif game["score2"] > game["score1"]:
        natija = "🤖 Bot yutdi!"
    else:
        natija = "🤝 Durrang!"
    
    bot.reply_to(message, f"🏁 O'yin tugadi!\n\n⚽ Yakuniy hisob:\n{game['player1']} {game['score1']} - {game['score2']} Bot 🤖\n\n{natija}")

print("Futbol bot ishga tushdi! ✅")
bot.polling(none_stop=True)