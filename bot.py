

import telebot
import random

bot = telebot.TeleBot(token)

jokes = ["Зачем птицы летают в теплые края? — Потому что идти пешком долго.","Почему французы едят улиток? — Они не любят фастфуд!","Почему микроскопу нельзя верить? — Он все преувеличивает."]

# Handle '/start' and '/help'
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message.chat.id, "привет!")

@bot.message_handler(commands=['info'])
def info(message):
    bot.send_message(message.chat.id, "отправте сообщение и бот вам ответит")

@bot.message_handler(commands=['joke'])
def send_joke(message):
    random_joke = random.choice(jokes)
    bot.send_message(message.chat.id, random_joke)


# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()