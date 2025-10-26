import telebot
import os, random
from bot_logic import gen_pass, gen_emodji, flip_coin  # Импортируем функции из bot_logic
    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("8331221027:AAFE4WXyyIWo24XtB_BYLmKkYb6jQbEEofA")
plastics = ['Вот ссылки на поделки из пластика https://yandex.kz/video/preview/12758611254253245690?utm_source=telegram&utm_medium=social&utm_campaign=share ,Второй https://yandex.kz/video/preview/12758611254253245690?utm_source=telegram&utm_medium=social&utm_campaign=share'
           ,'Для утилизации пластика можно использовать следующие методы:Механическая переработка (рециклинг). Отходы поступают на завод, где их дробят на мелкие фракции. Из полученного материала производят товары методом термического формования. 23Химическая переработка. Подразумевает разложение полимерных отходов на составляющие и их последующее восстановление обратно в сырьё для изготовления пластика. Этот способ дорогостоящий, поэтому широкого распространения не нашёл. 1Термическая утилизация. При этом способе пластик переплавляют. Один из самых распространённых методов — пиролиз. Сначала полимерные отходы сортируют, затем дробят на специальном оборудовании и промывают. После сырьё отправляется в реактор, где расплавляется при температуре до 800 °С. В процессе пиролиза пластик разлагается в газообразной среде на простые углеводородные соединения, которые в дальнейшем разделяются на фракции. 1Сжигание. Это эффективный метод утилизации пластиков, непригодных для переработки из-за своего состава, неправильного сбора и хранения пластикового сырья или потери потенциала к переработке из-за многократного использования пластика. Продуктом энергетической утилизации пластикового мусора являются электричество, тепло и зола, которая может быть использована в строительстве. 23Также можно сдавать пластик в специальные пункты приёма вторсырья, заранее уточнив, какой пластик можно сдавать в конкретный пункт и каковы правила приёма и требования к его поставке. 5'
           ]
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот.Я знаю комманды /hello, /bye, /emodji,/game,/mem,/animals")
    
@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")
@bot.message_handler(commands=['animals'])
def send_hello(message):
    bot.reply_to(message, "Мне нравится коты")
    
bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")  
@bot.message_handler(commands=['game'])
def send_bye(message):
    bot.reply_to(message, "Создатель получил все достижение в этих играх, Cuphead, Half life2 и 1 эпизод,Cult of the lamp!")  
@bot.message_handler(commands=['mem'])
def send_mem(message):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)
@bot.message_handler(commands=['plastic'])
def send_plastic(message): 
    bot.reply_to(message, f"Вот способы утелизации': {random.choice(plastics)}")
@bot.message_handler(commands=['emodji'])
def send_emodji(message):
    emodji = gen_emodji()
    bot.reply_to(message, f"Вот эмоджи': {emodji}")
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)




    
bot.polling()