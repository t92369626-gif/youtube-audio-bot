import os

# Configuración del bot - USA TU TOKEN REAL
BOT_TOKEN = "8552782979:AAGwVhf-QyNM8xlE56-T5g_ui0xm1HVflh0"
DOWNLOAD_FOLDER = "downloads"

# Configuración de yt-dlp para solo audio
YT_DLP_OPTIONS = {
    'format': 'bestaudio/best',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
    'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s'),
}