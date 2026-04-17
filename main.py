import telebot

from bot_logic import detect_cat

bot = telebot.TeleBot("<TOKEN>")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я телеграм бот детектор ии котов")

@bot.message_handler(content_types=['photo'])
def dowload_photo(message):
    try:
        file_info = bot.get_file(message.photo[-1].file_id)
        file_name = file_info.file_path.split('/')[-1]
        downloaded_file = bot.download_file(file_info.file_path)
        with open(file_name, 'wb') as new_file: 
            new_file.write(downloaded_file)
        bot.reply_to(message, "удалось сохранить картинку")
        bot.send_message(message.chat.id, f"На твоей картинке мне удалось распознать{detect_cat(file_name)[0]} на сторлко то процентов {detect_cat(file_name)[1]*100}%")
    except:
        bot.reply_to(message, "Не удалось сохранить картинку или возникла проблема с распознанием")

@bot.message_handler(content_types=['text'])
def send_error(message):
    bot.reply_to(message, "не картинка")



bot.polling()