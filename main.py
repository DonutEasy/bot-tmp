from telegram import Update, KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

TOKEN = "8447043540:AAE6vUVrOGbs4_WI1ie7V9icA-Ptq2BKiUY"
application = ApplicationBuilder().token(TOKEN).build()

async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
   keyboard = ReplyKeyboardMarkup([
      [KeyboardButton("bon"), KeyboardButton('mp3')],
      [KeyboardButton('adios')]
   ])

   await update.message.reply_text('Teclado enviado..', reply_markup=keyboard)
   print(update.message.text)

async def saludar_o_despedir(update:Update, context:ContextTypes.DEFAULT_TYPE):
   if update.message.text == 'bon':
      await update.message.reply_text('descargando bon...', reply_markup=ReplyKeyboardRemove()) # elminar teclaod con 'ReplyKeyboardRemove()'
   elif update.message.text == 'mp3':
      await update.message.reply_text('descargando mp3...')
   elif update.message.text == 'adios':
      await update.message.reply_sticker("CAACAgIAAxkBAAFAHn5pWR1iCSOgqRwOjPk02Fr4TC-9aQACjhUAAmasKUn_z6E4VWOjKTgE", reply_markup=ReplyKeyboardRemove())
      # Para esto usamos el bot de telegram 'Telegram Bot Raw'

application.add_handler( CommandHandler('start', start) )
application.add_handler( MessageHandler(filters.ALL, saludar_o_despedir) )

application.run_polling(allowed_updates=Update.ALL_TYPES)