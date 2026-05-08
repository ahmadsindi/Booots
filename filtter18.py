import telebot
import requests

bot = telebot.TeleBot("8382039449:AAGwRXoK-B61t9BK2_FjckZYdtxfMHuP7hk")

SIGHTENGINE_USER = "1915566800"
SIGHTENGINE_SECRET = "FXAGKt8RgiHu4GZq45xJhDiGVFqaHsBP"

# ===== Check Admin =====
def is_admin(message):
    try:
        member = bot.get_chat_member(message.chat.id, message.from_user.id)
        return member.status in ["administrator", "creator"]
    except:
        return False


# ===== /start =====
@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.InlineKeyboardMarkup()
    add_btn = telebot.types.InlineKeyboardButton(
        text="➕  𝗔𝗗𝗗 𝗕𝗢𝗧 𝗧𝗢 𝗚𝗥𝗢𝗨𝗣",
        url=f"https://t.me/{bot.get_me().username}?startgroup=add"
    )
    markup.add(add_btn)

    msg = (
        "👋 <b>𝗛𝗘𝗟𝗟𝗢, 𝗪𝗘𝗟𝗖𝗢𝗠𝗘!</b>\n\n"
        "🔐 <b>𝗕𝗢𝗧 𝗙𝗘𝗔𝗧𝗨𝗥𝗘𝗦:</b>\n"
        "• <b>𝗔𝗨𝗧𝗢 𝗗𝗘𝗟𝗘𝗧𝗘 +18 𝗜𝗠𝗔𝗚𝗘𝗦</b>\n\n"
        "📌 <b>𝗛𝗢𝗪 𝗧𝗢 𝗨𝗦𝗘:</b>\n"
        "1- <b>𝗔𝗗𝗗 𝗕𝗢𝗧 𝗧𝗢 𝗚𝗥𝗢𝗨𝗣</b>\n"
        "2- <b>𝗠𝗔𝗞𝗘 𝗕𝗢𝗧 𝗔𝗗𝗠𝗜𝗡</b>\n\n"
        "👇 <b>𝗖𝗟𝗜𝗖𝗞 𝗕𝗘𝗟𝗢𝗪</b>\n\n"
        "👨‍💼 <b>𝗢𝗪𝗡𝗘𝗥: @ahmed_snde</b>"
    )

    bot.send_message(message.chat.id, msg, parse_mode="HTML", reply_markup=markup)


# ===== /help =====
@bot.message_handler(commands=['help'])
def help_cmd(message):
    start(message)


# ===== NSFW CHECK SAFE =====
def check_nsfw_bytes(image_bytes):
    try:
        api = "https://api.sightengine.com/1.0/check.json"
        files = {'media': ('image.jpg', image_bytes, 'image/jpeg')}
        data = {
            'models': 'nudity',
            'api_user': SIGHTENGINE_USER,
            'api_secret': SIGHTENGINE_SECRET
        }

        r = requests.post(api, data=data, files=files, timeout=10)
        return r.json()

    except Exception as e:
        print("API ERROR:", e)
        return None  # ❗ fallback


# ===== FILTER =====
@bot.message_handler(content_types=['photo', 'document'])
def filter_media(message):

    if is_admin(message):
        return

    chat = message.chat.id
    msg_id = message.message_id

    file_id = None

    if message.content_type == "photo":
        file_id = message.photo[-1].file_id

    elif message.content_type == "document":
        if message.document.mime_type.startswith("image"):
            file_id = message.document.file_id

    if not file_id:
        return

    try:
        file_info = bot.get_file(file_id)
        file_bytes = bot.download_file(file_info.file_path)
    except:
        return  # ❗ avoid crash

    result = check_nsfw_bytes(file_bytes)

    # ❗ if API failed → ignore safely
    if not result:
        return

    nudity = result.get("nudity", {}).get("raw", 0)

    if nudity > 0.10:
        try:
            bot.delete_message(chat, msg_id)
        except:
            pass

        username = message.from_user.username
        user_text = f"@{username}" if username else f"𝗜𝗗:{message.from_user.id}"

        bot.send_message(
            chat,
            f"🔞🚫 <b>𝗔𝗗𝗨𝗟𝗧 𝗖𝗢𝗡𝗧𝗘𝗡𝗧 𝗜𝗦 𝗡𝗢𝗧 𝗔𝗟𝗟𝗢𝗪𝗘𝗗!</b>\n👤 <b>{user_text}</b>",
            parse_mode="HTML"
        )


# ===== RUN =====
bot.polling(none_stop=True)