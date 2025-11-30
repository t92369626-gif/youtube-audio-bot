@echo off
chcp 65001 >nul
title YouTube Audio Bot
color 0A

echo.
echo ========================================
echo    BOT DESCARGADOR DE AUDIO YOUTUBE
echo ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python no está instalado o no está en el PATH
    echo.
    echo Soluciones:
    echo 1. Instala Python desde https://python.org
    echo 2. O agrega Python al PATH del sistema
    echo.
    pause
    exit /b 1
)

REM Verificar si estamos en la carpeta correcta
if not exist "bot.py" (
    echo ❌ ERROR: No se encuentra bot.py
    echo.
    echo Asegúrate de que este archivo BAT esté en:
    echo D:\10 MIs_proyectos\TELEGRAM BOTS\youtube_audio_bot
    echo.
    pause
    exit /b 1
)

REM Verificar dependencias RÁPIDAMENTE (sin instalar)
echo 🔍 Verificando entorno...
python -c "import telegram, yt_dlp, ffmpeg" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Faltan algunas dependencias
    echo 📦 Ejecuta install_dependencies.bat primero
    echo.
    pause
    exit /b 1
)

echo ✅ Python y dependencias verificadas
echo 🚀 Iniciando el bot...
echo.
echo 💡 Presiona Ctrl+C para detener el bot
echo.

REM Iniciar el bot
python bot.py

REM Mensaje cuando el bot se detiene
echo.
echo ⚠️  El bot se ha detenido
echo.
pause