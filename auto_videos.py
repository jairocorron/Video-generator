import os
import time
from gtts import gTTS
from moviepy.editor import *
import ollama
from pytrends.request import TrendReq

def generar_prompt():
    pytrends = TrendReq(hl='es-CO', tz=360)
    tendencias = pytrends.trending_searches(pn='colombia')
    tema = tendencias[0][0]
    prompt = f"Crea un guion corto, motivador y llamativo sobre: {tema}"
    response = ollama.chat(model="llama3", messages=[{"role": "user", "content": prompt}])
    return tema, response['message']['content']

def generar_audio(texto, archivo):
    tts = gTTS(text=texto, lang="es")
    tts.save(archivo)

def generar_video(texto, duracion, salida):
    audio_file = "audio.mp3"
    generar_audio(texto, audio_file)
    
    # Fondo aleatorio
    fondo = os.path.join("fondos", "fondo1.jpg")
    imagen = ImageClip(fondo).set_duration(duracion).resize(height=720)

    audio = AudioFileClip(audio_file)
    texto_clip = TextClip(texto, fontsize=50, color="white", bg_color="black", size=(720, 200))
    texto_clip = texto_clip.set_duration(duracion).set_position(("center","bottom"))
    
    final = CompositeVideoClip([imagen, texto_clip]).set_audio(audio)
    final.write_videofile(salida, fps=24)

if __name__ == "__main__":
    duracion = int(input("Duración del video en segundos: "))
    intervalo = int(input("Generar cada cuántos minutos: "))
    carpeta = input("Carpeta de salida: ")
    os.makedirs(carpeta, exist_ok=True)

    while True:
        tema, guion = generar_prompt()
        nombre = f"{carpeta}/video_{tema}.mp4".replace(" ", "_")
        generar_video(guion, duracion, nombre)
        print(f"✅ Video generado: {nombre}")
        time.sleep(intervalo * 60)
