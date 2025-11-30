import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from config import BOT_TOKEN, DOWNLOAD_FOLDER
from utils.download_audio import download_audio

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Mensaje de bienvenida"""
    welcome_text = """
    🎵 **Bot Descargador de Audio de YouTube** 🎵
    
    Envíame un enlace de YouTube y te devolveré el audio en formato MP3.
    
    **Comandos disponibles:**
    /start - Mostrar este mensaje
    /help - Ayuda
    
    ¡Envía un enlace de YouTube para comenzar!
    """
    await update.message.reply_text(welcome_text)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Mensaje de ayuda"""
    help_text = """
    **Cómo usar este bot:**
    
    1. Copia un enlace de YouTube
    2. Pega el enlace aquí
    3. Espera a que procese el audio
    4. Recibe el archivo MP3
    
    **Ejemplo de enlace:**
    https://www.youtube.com/watch?v=XXXXXXXXXXX
    
    El bot solo funciona con enlaces públicos de YouTube.
    """
    await update.message.reply_text(help_text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manejar mensajes con enlaces de YouTube"""
    user_message = update.message.text
    
    # Verificar si es un enlace de YouTube
    if 'youtube.com/watch' in user_message or 'youtu.be/' in user_message:
        await update.message.reply_text("⏳ Descargando audio... Esto puede tomar unos segundos.")
        
        # Descargar audio
        audio_file, result = download_audio(user_message)
        
        if audio_file and os.path.exists(audio_file):
            # Enviar el archivo de audio
            with open(audio_file, 'rb') as audio:
                await update.message.reply_audio(
                    audio=audio,
                    caption=f"🎵 {result}"
                )
            
            # Limpiar archivo temporal
            try:
                os.remove(audio_file)
            except:
                pass
                
        else:
            await update.message.reply_text(f"❌ Error: {result}")
    else:
        await update.message.reply_text("⚠️ Por favor, envía un enlace válido de YouTube.")

def main():
    """Función principal"""
    # Crear aplicación
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Manejar comandos
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    
    # Manejar mensajes
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Iniciar bot
    print("🤖 Bot iniciado...")
    application.run_polling()

if __name__ == '__main__':
    main()