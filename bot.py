import telebot

# حط توكن البوت هنا
TOKEN = "8847782774:AAHOJdtgy_iSoIHIb49Wnax6twIEj70XuMc"

bot = telebot.TeleBot(TOKEN)

# أمر /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "طيييييييططط")

print("البوت شغال...")

bot.infinity_polling()