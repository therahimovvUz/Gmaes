import telebot
from telebot.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

TOKEN = "8721630482:AAE__aFlQkHd522cSwRXZhCdBqMzKDJcK0U"
admin = "6900912759"
bot = telebot.TeleBot(TOKEN)

# Game Bot kodi
# Manba — @Org_Coder (chopilmasin!!)
# Tarqatildi — @TexnoPHPuz (kanalida!!)

reply_kb = ReplyKeyboardMarkup(resize_keyboard=True)
reply_kb.add(KeyboardButton("🛒 Korzinka o'yini"),KeyboardButton("👹 Happy Game [Horror]"))
reply_kb.add(KeyboardButton("💣 Combat Master"),KeyboardButton("🔥 Hitman Sniper"))
reply_kb.add(KeyboardButton("🏝 Survival on Raft"),KeyboardButton("🚜 Farming Simulator 23"))

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "<b>👋 Assalomu alaykum, botimizga xush kelibsiz!</b>",
        parse_mode="HTML",
        reply_markup=reply_kb
    )

@bot.message_handler(func=lambda message: True)
def buttons(message):
    chat_id = message.chat.id
    text = message.text

    if text == "🛒 Korzinka o'yini":
        inline_kb = InlineKeyboardMarkup()
        inline_kb.add(
            InlineKeyboardButton("🔙 Orqaga", callback_data="orqaga")
        )
        msg = bot.send_document(
            chat_id,
            "https://t.me/BotUchunAvatarka/126",
            caption="<b>🚀 Ushbu o'yinda o'zingizni shaxsiy magazingizni ochib, mahsulotlarni sotib olib sotishingiz mumkin 😉</b>\n\n<u>📝 O'yin haqida qanday fikrda ekanligingizni hoziroq botga yuboring ❗</u>",
            parse_mode="HTML",
            reply_markup=inline_kb
        )
        bot.register_next_step_handler(msg, fikr)

    if text == "👹 Happy Game [Horror]":
        inline_kb = InlineKeyboardMarkup()
        inline_kb.add(
            InlineKeyboardButton("🔙 Orqaga", callback_data="orqaga")
        )
        msg = bot.send_document(
            chat_id,
            "https://t.me/BotUchunAvatarka/127",
            caption="<b>🔥 Ushbu o'yin dahshatni yaxshi ko'radiganlar uchun 😉</b>\n\n<blockquote><b>👹 Happy Game sizni boy tasavvurga ega bolaning o'rniga qo'yadi. Kechasi rasm chizgandan so'ng, qahramon uxlashga yotadi va u erda uning tasavvurlari qo'rqinchli holda o'ynay boshlaydi 💀</b></blockquote>\n\n<u>📝 O'yin haqida qanday fikrda ekanligingizni hoziroq botga yuboring ❗</u>",
            parse_mode="HTML",
            reply_markup=inline_kb
        )
        bot.register_next_step_handler(msg, fikr)
        
    if text == "💣 Combat Master":
        inline_kb = InlineKeyboardMarkup()
        inline_kb.add(
            InlineKeyboardButton("🔙 Orqaga", callback_data="orqaga")
        )
        msg = bot.send_document(
            chat_id,
            "https://t.me/BotUchunAvatarka/128",
            caption="<b>💣 Combat Master Mobile FPS - Dinamik janglarda yuklamaga dosh bera olasizmi, asta-sekin aniq strategiyalarni ishlab chiqish va ularni amalga oshirish bo‘yicha mutaxassisga aylanib borasizmi? Tezkor ko‘p sonli otishmalar, sakrashlar va parkur harakatlari, slaydlar, murakkab joylarga ko‘tarilishlar, aniq pichoq uloqtirishlar, hayajonli harakatlar, ta’sirli qurollar va boshqalar otishma qurollarini sevuvchilar va o‘z qobiliyatlarini keraksiz maqsadlardan qutulishda sinab ko‘rishga tayyorlar uchun maxsus yaratilgan ✅</b>\n\n<u>📝 O'yin haqida qanday fikrda ekanligingizni hoziroq botga yuboring ❗</u>",
            parse_mode="HTML",
            reply_markup=inline_kb
        )
        bot.register_next_step_handler(msg, fikr)
        
    if text == "🔥 Hitman Sniper":
        inline_kb = InlineKeyboardMarkup()
        inline_kb.add(
            InlineKeyboardButton("🔙 Orqaga", callback_data="orqaga")
        )
        msg = bot.send_document(
            chat_id,
            "https://t.me/BotUchunAvatarka/129",
            caption="<b>🔥 Hitman: Sniper - bu seriyadagi tanish qahramon ishtirokidagi ajoyib otishma galereyasi. O'yin syujeti quyoshli Chernogoriyada bo'lib o'tadi. Har kuni siz yangi buyruqlar va topshiriqlar olasiz; nishoningizni tanlang va ovga chiqasiz. Qahramoningiz snayper miltig'i bilan ajoyib ishlaydi, ammo uni takomillashtirish uchun har doim joy bor, shuning uchun siz birin-ketin topshiriqlarni bajarganingiz sayin, siz yangi qurollar uchun qismlar to'playsiz va ularni yig'ish uchun chizmalar olasiz ✅</b>\n\n<u>📝 O'yin haqida qanday fikrda ekanligingizni hoziroq botga yuboring ❗</u>",
            parse_mode="HTML",
            reply_markup=inline_kb
        )
        bot.register_next_step_handler(msg, fikr)
        
    if text == "🏝 Survival on Raft":
        inline_kb = InlineKeyboardMarkup()
        inline_kb.add(
            InlineKeyboardButton("🔙 Orqaga", callback_data="orqaga")
        )
        msg = bot.send_document(
            chat_id,
            "https://t.me/BotUchunAvatarka/130",
            caption="<b>🏝 Survival on Raft: Ocean Nomad – Simulator – Android uchun ajoyib simulyator bo‘lib, unda siz qayiqqa chiqib omon qolishingiz kerak bo‘ladi. Ushbu o‘yinda RPG va shooter elementlari aralashgan bo‘lib, siz qayiqqa chiqib okeanni o‘rganishingiz va o‘zingizga oziq-ovqat topishingiz kerak bo‘ladi ✅</b>\n\n<u>📝 O'yin haqida qanday fikrda ekanligingizni hoziroq botga yuboring ❗</u>",
            parse_mode="HTML",
            reply_markup=inline_kb
        )
        bot.register_next_step_handler(msg, fikr)
        
    if text == "🚜 Farming Simulator 23":
        inline_kb = InlineKeyboardMarkup()
        inline_kb.add(
            InlineKeyboardButton("🔙 Orqaga", callback_data="orqaga")
        )
        msg = bot.send_document(
            chat_id,
            "https://t.me/BotUchunAvatarka/128",
            caption="<b>🚜 Farming Simulator 23 - Fermerchilikka asoslangan ajoyib o’yinlardan biri! Play Marketda pullik bizda tekin ‼️</b>\n\n<u>📝 O'yin haqida qanday fikrda ekanligingizni hoziroq botga yuboring ❗</u>",
            parse_mode="HTML",
            reply_markup=inline_kb
        )
        bot.register_next_step_handler(msg, fikr)

@bot.callback_query_handler(func=lambda call: True)
def inline_button(call):
    if call.data == "orqaga":
        bot.delete_message(call.message.chat.id, call.message.message_id)

        org_kb = ReplyKeyboardMarkup(resize_keyboard=True)
        org_kb.add(KeyboardButton("🛒 Korzinka o'yini"), KeyboardButton("👹 Happy Game [Horror]"))
        org_kb.add(KeyboardButton("💣 Combat Master"),KeyboardButton("🔥 Hitman Sniper"))
        org_kb.add(KeyboardButton("🏝 Survival on Raft"),KeyboardButton("🚜 Farming Simulator 23"))

        bot.send_message(
            call.message.chat.id,
            "<b>👋 Assalomu alaykum, botimizga xush kelibsiz!</b>",
            parse_mode="HTML",
            reply_markup=org_kb
        )

def fikr(message):
    text = message.text
    bot.send_message(
        message.chat.id,
        f"<b>✅ Fikringiz qabul qilindi va adminlarga yuborildi 😉</b>",
        parse_mode="HTML"
    )
    bot.send_message(
        admin,
        f"<b>📖 Fikr bildirildi 👇</b>\n\n<blockquote>{text}</blockquote>\n\n<b>🆔 ID raqami:</b> <code>{message.chat.id}</code>",
        parse_mode="HTML"
    )

print("ORG CODER")
bot.infinity_polling()