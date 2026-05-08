import telebot
import re
import os

bot = telebot.TeleBot("8737287015:AAFUkNtXcMi1NYvhsV7-RdH2R2Ev95-mtbE")

USERS_FILE = "users.txt"
OWNER_ID = 6231439063

# ---------- Save User ----------
def save_user(user_id):
    if not os.path.exists(USERS_FILE):
        open(USERS_FILE, "w").close()

    with open(USERS_FILE, "r") as f:
        users = f.read().splitlines()

    if str(user_id) not in users:
        with open(USERS_FILE, "a") as f:
            f.write(str(user_id) + "\n")

# ---------- Check Admin ----------
def is_admin(message):
    try:
        mem = bot.get_chat_member(message.chat.id, message.from_user.id)
        return mem.status in ["administrator", "creator"]
    except:
        return False

# ---------- /start ----------
@bot.message_handler(commands=['start'])
def start(message):

    save_user(message.from_user.id)

    markup = telebot.types.InlineKeyboardMarkup()
    add_btn = telebot.types.InlineKeyboardButton(
        text="➕  𝗔𝗱𝗱 𝗕𝗼𝘁 𝗧𝗼 𝗚𝗿𝗼𝘂𝗽",
        url=f"https://t.me/{bot.get_me().username}?startgroup=add"
    )
    markup.add(add_btn)

    bot.send_message(
        message.chat.id,
        "👋 𝗛𝗘𝗟𝗟𝗢, 𝗪𝗘𝗟𝗖𝗢𝗠𝗘!\n\n"
        "🔐 𝗕𝗢𝗧 𝗙𝗘𝗔𝗧𝗨𝗥𝗘𝗦:\n"
        "• 𝗔𝗨𝗧𝗢 𝗗𝗘𝗟𝗘𝗧𝗘 𝗔𝗟𝗟 𝗟𝗜𝗡𝗞𝗦\n"
        "• 𝗢𝗡𝗟𝗬 𝗔𝗗𝗠𝗜𝗡𝗦 𝗖𝗔𝗡 𝗦𝗘𝗡𝗗 𝗟𝗜𝗡𝗞𝗦\n\n"
        "📌 𝗛𝗢𝗪 𝗧𝗢 𝗨𝗦𝗘:\n"
        "1- 𝗔𝗗𝗗 𝗕𝗢𝗧 𝗧𝗢 𝗚𝗥𝗢𝗨𝗣\n"
        "2- 𝗠𝗔𝗞𝗘 𝗜𝗧 𝗔𝗗𝗠𝗜𝗡\n\n"
        "👇 𝗖𝗟𝗜𝗖𝗞 𝗕𝗘𝗟𝗢𝗪\n\n"
        "👨‍💼 𝗢𝗪𝗡𝗘𝗥: @ahmed_snde",
        reply_markup=markup
    )

# ---------- /help ----------
@bot.message_handler(commands=['help'])
def help_cmd(message):

    markup = telebot.types.InlineKeyboardMarkup()
    add_btn = telebot.types.InlineKeyboardButton(
        text="➕  𝗔𝗱𝗱 𝗕𝗼𝘁 𝗧𝗼 𝗚𝗿𝗼𝘂𝗽",
        url=f"https://t.me/{bot.get_me().username}?startgroup=add"
    )
    markup.add(add_btn)

    bot.send_message(
        message.chat.id,
        "👋 𝗛𝗘𝗟𝗟𝗢, 𝗪𝗘𝗟𝗖𝗢𝗠𝗘!\n\n"
        "🔐 𝗕𝗢𝗧 𝗙𝗘𝗔𝗧𝗨𝗥𝗘𝗦:\n"
        "• 𝗔𝗨𝗧𝗢 𝗗𝗘𝗟𝗘𝗧𝗘 𝗔𝗟𝗟 𝗟𝗜𝗡𝗞𝗦\n"
        "• 𝗢𝗡𝗟𝗬 𝗔𝗗𝗠𝗜𝗡𝗦 𝗖𝗔𝗡 𝗦𝗘𝗡𝗗 𝗟𝗜𝗡𝗞𝗦\n\n"
        "📌 𝗛𝗢𝗪 𝗧𝗢 𝗨𝗦𝗘:\n"
        "1- 𝗔𝗗𝗗 𝗕𝗢𝗧 𝗧𝗢 𝗚𝗥𝗢𝗨𝗣\n"
        "2- 𝗠𝗔𝗞𝗘 𝗜𝗧 𝗔𝗗𝗠𝗜𝗡\n\n"
        "👇 𝗖𝗟𝗜𝗖𝗞 𝗕𝗘𝗟𝗢𝗪\n\n"
        "👨‍💼 𝗢𝗪𝗡𝗘𝗥: @ahmed_snde",
        reply_markup=markup
    )

# ---------- /id ----------
@bot.message_handler(commands=['id'])
def send_ids(message):

    if message.from_user.id != OWNER_ID:
        bot.reply_to(message, "❌ 𝗬𝗼𝘂 𝗮𝗿𝗲 𝗻𝗼𝘁 𝗮𝗹𝗹𝗼𝘄𝗲𝗱")
        return

    if not os.path.exists(USERS_FILE):
        bot.reply_to(message, "𝗡𝗼 𝘂𝘀𝗲𝗿𝘀 𝘆𝗲𝘁")
        return

    with open(USERS_FILE, "rb") as f:
        bot.send_document(message.chat.id, f)

# ---------- Broadcast ----------
@bot.message_handler(commands=['broadcast'])
def broadcast(message):

    if message.from_user.id != OWNER_ID:
        bot.reply_to(message, "❌ 𝗬𝗼𝘂 𝗮𝗿𝗲 𝗻𝗼𝘁 𝗮𝗹𝗹𝗼𝘄𝗲𝗱")
        return

    text = message.text.replace("/broadcast", "").strip()

    if not text:
        bot.reply_to(message, "⚠️ 𝗪𝗿𝗶𝘁𝗲 𝗮 𝗺𝗲𝘀𝘀𝗮𝗴𝗲")
        return

    if not os.path.exists(USERS_FILE):
        bot.reply_to(message, "𝗡𝗼 𝘂𝘀𝗲𝗿𝘀")
        return

    sent = 0

    with open(USERS_FILE, "r") as f:
        users = f.read().splitlines()

    for user_id in users:
        try:
            bot.send_message(user_id, text)
            sent += 1
        except:
            pass

    bot.reply_to(message, f"✅ 𝗦𝗲𝗻𝘁 𝘁𝗼 {sent} 𝘂𝘀𝗲𝗿𝘀")

# ---------- Link Filter ----------
@bot.message_handler(func=lambda m: True)
def link_filter(message):

    if message.chat.type not in ["group", "supergroup"]:
        return

    text = message.text or message.caption or ""

    is_link = False

    if message.entities:
        for ent in message.entities:
            if ent.type in ["url", "text_link", "mention"]:
                is_link = True
                break

    if re.search(r"(https?://\S+|t\.me/\S+|@\w+|\b\w+\.\w+\b)", text):
        is_link = True

    if not is_link:
        return

    if is_admin(message):
        return

    chat = message.chat.id
    msg = message.message_id

    try:
        bot.delete_message(chat, msg)
    except:
        pass

    username = message.from_user.username
    user_text = f"@{username}" if username else f"User ID: {message.from_user.id}"

    bot.send_message(chat, f"🚫 𝗟𝗜𝗡𝗞 𝗦𝗛𝗔𝗥𝗜𝗡𝗚 𝗜𝗦 𝗡𝗢𝗧 𝗔𝗟𝗟𝗢𝗪𝗘𝗗\n👤 {user_text}")

bot.polling()