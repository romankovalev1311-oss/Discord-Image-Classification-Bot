import telebot

bot = telebot.TeleBot('')

@bot.message_handler(commands=['start'])
def send_start(message):
    bot.send_message(message.chat.id, 'Привет, я бот')
    
@bot.message_handler(content_types=['photo'])
def send_answer(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
    bot.send_message(message.chat.id, 'Фото получено!')
    
bot.infinity_polling()

@bot.message_handler(commands=['Srabhi'])
def get_class(message):
    get_class(model_path="keras_Model.h5", labels_path="labels.txt", image_path="c:\Users\Роман\Pictures\Saved Pictures\nBkSUhL2hFIvns--I76BvMKnxdDs95C-yyqYy7jLs2KQeXqLBmmcmzZh59JUtRPBsdaJqSfJd54qEr7t1mNwKSGK7WY=f1UhDtZRgW3-1bkRuLVfhA.jpg")
    get_class(model_path="keras_Model.h5", labels_path="labels.txt", image_path="c:\Users\Роман\Pictures\Saved Pictures\66e493f622000020005697c0-pic4_zoom-1500x1500-72780.jpg")