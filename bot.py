import telebot
from telebot import types
import requests

# --- [ الإعدادات - غير التوكن هنا ] ---
TOKEN = '7611090333:AAFlq2ZfKq9_Zk8-8a_6dE_daf887853ba9' # حط التوكن بتاعك هنا
bot = telebot.TeleBot(TOKEN)

# --- [ قائمة الأسعار والأزرار ] ---
def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("🔱 أسعار الرشق", callback_data="prices")
    btn2 = types.InlineKeyboardButton("📥 محمل الفيديوهات", callback_data="downloader")
    btn3 = types.InlineKeyboardButton("👤 المطور", url="https://t.me/Kheladsh")
    markup.add(btn1, btn2, btn3)
    return markup

# --- [ أمر البداية /start ] ---
@bot.message_handler(commands=['start'])
def welcome(message):
    user_name = message.from_user.first_name
    caption = f"🚀 أهلاً بك يا {user_name} في بوت V-INFINITY PRO\n\nالبوت شغال الآن على السيرفر 24 ساعة بمزاج عالي! 🔥"
    bot.send_message(message.chat.id, caption, reply_markup=main_menu())

# --- [ التعامل مع الضغط على الأزرار ] ---
@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    if call.data == "prices":
        prices_text = (
            "💰 **قائمة أسعار الرشق (الجديدة):**\n"
            "━━━━━━━━━━━━━━\n"
            "🔹 تيك توك (1000 متابع) : 50 ج\n"
            "🔹 تيك توك (1000 لايك) : 80 ج\n"
            "🔹 انستقرام (1000 متابع) : 25 ج\n"
            "━━━━━━━━━━━━━━\n"
            "⚠️ للطلب تواصل مع @Kheladsh"
        )
        bot.edit_message_text(prices_text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=main_menu())
    
    elif call.data == "downloader":
        bot.answer_callback_query(call.id, "ابعث رابط الفيديو (تيك توك / يوتيوب) الآن!")
        bot.send_message(call.message.chat.id, "📥 ارسل رابط الفيديو اللي عايز تحمله:")

# --- [ تشغيل البوت ] ---
print("✅ Bot is running on the Server...")
bot.infinity_polling()
