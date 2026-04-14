import telebot
import requests
import time
from telebot import types

# --- البيانات الأساسية ---
BOT_TOKEN = '8794714895:AAE1gB62Lv6rqvMxJ3FEZEJapjFGhWPea1M'
SMM_API_KEY = '3c20aa3a01c8b94bdc506bae7c759411624005a0'
SMM_URL = 'https://securesmm.com/api/v2'
MAIN_ADMIN = 8681389929 
PAYMENT_NUMBER = "01060429613"

bot = telebot.TeleBot(BOT_TOKEN)

# --- قائمة الخدمات والأسعار ---
SERVICES_CONFIG = {
    "TikTok 🎵": {
        "❤️ لايكات": {"id": "3064", "price": 10},
        "👤 متابعين": {"id": "3156", "price": 100},
        "👁️ مشاهدات": {"id": "2040", "price": 2}
    },
    "Instagram 📸": {
        "❤️ لايكات": {"id": "2834", "price": 15},
        "👤 متابعين": {"id": "3145", "price": 45}
    },
    "Facebook 💙": {
        "👤 متابعين": {"id": "2112", "price": 70},
        "👍 لايكات": {"id": "2120", "price": 25}
    }
}

user_orders = {}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    for platform in SERVICES_CONFIG.keys():
        markup.add(platform)
    bot.send_message(message.chat.id, "🔥 أهلاً بك في بوت أبطال السيرفيس!\nاختر المنصة:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text in SERVICES_CONFIG.keys())
def select_platform(message):
    platform = message.text
    user_orders[message.chat.id] = {'platform': platform}
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for s in SERVICES_CONFIG[platform].keys(): markup.add(s)
    markup.add("🔙 رجوع")
    bot.send_message(message.chat.id, f"خدمات {platform}:", reply_markup=markup)

@bot.message_handler(func=lambda m: any(m.text in SERVICES_CONFIG[p] for p in SERVICES_CONFIG))
def ask_qty(message):
    uid = message.chat.id
    user_orders[uid]['service_name'] = message.text
    user_orders[uid]['service_info'] = SERVICES_CONFIG[user_orders[uid]['platform']][message.text]
    msg = bot.send_message(uid, "أدخل العدد المطلوب (أرقام فقط - الحد الأدنى 1000):")
    bot.register_next_step_handler(msg, calc_price)

def calc_price(message):
    uid = message.chat.id
    try:
        qty = int(message.text)
        if qty < 1000:
            bot.reply_to(message, "❌ الحد الأدنى 1000.")
            return
        total = (qty / 1000) * user_orders[uid]['service_info']['price']
        user_orders[uid].update({'qty': qty, 'total': total})
        msg = bot.send_message(uid, f"💰 التكلفة: {total} ج.م\nحول على فودافون كاش: `{PAYMENT_NUMBER}`\nوابعت سكرين شوت هنا:", parse_mode="Markdown")
        bot.register_next_step_handler(msg, get_ss)
    except: bot.reply_to(message, "أرسل أرقام فقط!")

def get_ss(message):
    if message.content_type != 'photo':
        bot.register_next_step_handler(message, get_ss)
        return
    user_orders[message.chat.id]['ss'] = message.photo[-1].file_id
    msg = bot.send_message(message.chat.id, "أرسل الرابط الآن:")
    bot.register_next_step_handler(msg, send_to_admin)

def send_to_admin(message):
    uid = message.chat.id
    order = user_orders[uid]
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("✅ تأكيد", callback_data=f"ok_{uid}"), types.InlineKeyboardButton("❌ رفض", callback_data=f"no_{uid}"))
    bot.send_photo(MAIN_ADMIN, order['ss'], caption=f"طلب جديد!\nالخدمة: {order['service_name']}\nالعدد: {order['qty']}\nالسعر: {order['total']}ج\nالرابط: {message.text}", reply_markup=markup)
    bot.send_message(uid, "✅ تم الإرسال للمطور، انتظر التأكيد.")

@bot.callback_query_handler(func=lambda call: True)
def handle_admin(call):
    action, cid = call.data.split('_')
    if action == "ok":
        bot.send_message(int(cid), "🚀 تم التأكيد! بدأ الرشق، انتظر نص ساعة.")
    else:
        bot.send_message(int(cid), "❌ تم الرفض، السكرين غير صحيح.")

while True:
    try:
        bot.polling(none_stop=True, interval=0, timeout=20)
    except Exception as e:
        time.sleep(5)
