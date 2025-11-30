import yt_dlp
import os
from config import YT_DLP_OPTIONS

def download_audio(youtube_url):
    """
    Descarga audio de YouTube y devuelve la ruta del archivo
    """
    try:
        # Limpiar la URL (remover parámetros extra)
        clean_url = youtube_url.split('?')[0]
        
        with yt_dlp.YoutubeDL(YT_DLP_OPTIONS) as ydl:
            # Obtener información del video
            info = ydl.extract_info(clean_url, download=False)
            
            # Verificar que es un video individual, no playlist
            if 'entries' in info:
                return None, "❌ Por favor envía un enlace de video individual, no una playlist completa."
            
            video_title = info.get('title', 'audio')
            
            # Descargar el audio
            print(f"📥 Descargando: {video_title}")
            ydl.download([clean_url])
            
            # Encontrar el archivo descargado
            downloaded_file = None
            for file in os.listdir("downloads"):
                if file.endswith('.mp3'):
                    downloaded_file = os.path.join("downloads", file)
                    break
            
            if downloaded_file and os.path.exists(downloaded_file):
                print(f"✅ Descarga completada: {downloaded_file}")
                return downloaded_file, video_title
            else:
                return None, "❌ No se pudo encontrar el archivo descargado"
            
    except yt_dlp.utils.DownloadError as e:
        return None, f"❌ Error de descarga: {str(e)}"
    except yt_dlp.utils.ExtractorError as e:
        return None, f"❌ Error al extraer información: {str(e)}"
    except Exception as e:
        return None, f"❌ Error inesperado: {str(e)}"