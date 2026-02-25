import telebot
import os

TOKEN = os.environ.get("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Daimon attivo.")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, "Ricevuto: " + message.text)

bot.polling()
