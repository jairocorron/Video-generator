# Generador Automático de Videos Virales

## Instalación
1. Instala Python 3.10+ en tu PC
2. Abre una terminal en esta carpeta y ejecuta:
   pip install -r requirements.txt
3. Instala Ollama desde https://ollama.com/download
4. Descarga el modelo:
   ollama pull llama3

## Ejecución
Ejecuta:
   python auto_videos.py

Configura:
- Duración del video (en segundos).
- Cada cuánto tiempo quieres que se genere (en minutos).
- Carpeta de salida.

## Crear .exe
Ejecuta:
   pyinstaller --onefile auto_videos.py

El ejecutable aparecerá en la carpeta /dist
