import logging
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext

# Esto es para que aparezcan mensajes en la terminal si algo sale mal
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# Tu token de BotFather (¡NO lo compartas!)
TOKEN = "8508270575:AAFaRA3jcvmCz-xM0iW2VQEQh78QI_Xu48s"

# Comando para /start
async def start(update: Update, context: CallbackContext):
    await update.message.reply_text('¡Hola! Soy tu bot. ¿Cómo estás?')

# Comando para /ayuda
async def ayuda(update: Update, context: CallbackContext):
    await update.message.reply_text('Comandos disponibles:\n/start - Saludo\n/ayuda - Esta ayuda\n/hora - Hora actual\n/info - Tu información\n/recordar - Preguntar color favorito')

# Comando para /hora
async def hora(update: Update, context: CallbackContext):
    ahora = datetime.now().strftime("%H:%M:%S")
    await update.message.reply_text(f'La hora actual es: {ahora}')

# Comando para /info
async def info(update: Update, context: CallbackContext):
    user = update.message.from_user
    await update.message.reply_text(
        f'👤 Tu información:\n'
        f'ID: {user.id}\n'
        f'Nombre: {user.first_name}\n'
        f'Usuario: @{user.username if user.username else "No tiene"}'
    )

# Comando para /recordar
async def recordar(update: Update, context: CallbackContext):
    await update.message.reply_text('¿Cuál es tu color favorito?')
    # Guardamos que estamos esperando una respuesta
    context.user_data['esperando'] = 'color'

# Cuando responde (ahora maneja DOS tipos de mensajes)
async def procesar_respuesta(update: Update, context: CallbackContext):
    if 'esperando' in context.user_data:
        if context.user_data['esperando'] == 'color':
            color = update.message.text
            await update.message.reply_text(f'¡{color} es un color genial! Lo recordaré.')
            # Guardamos el color en la memoria del usuario
            context.user_data['color_favorito'] = color
            # Limpiamos la espera
            del context.user_data['esperando']
            # Preguntamos si quiere ver su color guardado
            await update.message.reply_text('Escribe /micolor para ver tu color guardado')
    else:
        # Si no está esperando respuesta, responde normalmente
        await update.message.reply_text(f'Dijiste: {update.message.text}')

# Nuevo comando para ver el color guardado
async def micolor(update: Update, context: CallbackContext):
    if 'color_favorito' in context.user_data:
        color = context.user_data['color_favorito']
        await update.message.reply_text(f'Tu color favorito es: {color} 🎨')
    else:
        await update.message.reply_text('Aún no has dicho tu color favorito. Usa /recordar primero.')

# Función principal que "enciende" el bot
def main():
    # Crea la aplicación con tu token
    application = Application.builder().token(TOKEN).build()

    # Agrega TODOS los comandos (sin duplicados)
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("ayuda", ayuda))
    application.add_handler(CommandHandler("hora", hora))
    application.add_handler(CommandHandler("info", info))
    application.add_handler(CommandHandler("recordar", recordar))
    application.add_handler(CommandHandler("micolor", micolor))
    
    # IMPORTANTE: Agregar el procesador de respuestas ANTES del echo normal
    # Esto hará que primero revise si está esperando una respuesta especial
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, procesar_respuesta))
    
    # NOTA: Ya no necesitamos el "echo" normal porque procesar_respuesta hace ambas cosas

    # Enciende el bot y lo deja esperando mensajes
    print("Bot encendido. Presiona Ctrl+C para apagar.")
    application.run_polling()

if __name__ == '__main__':
    main()