import os
import time
import requests
from datetime import datetime
from moviepy.editor import VideoFileClip, ImageClip, TextClip, CompositeVideoClip
from utils.fetch_media import fetch_from_pexels, fetch_from_pixabay
from utils.text_overlay import generar_texto_tendencia
from config import OUTPUT_DIR, DURATION, INTERVAL, VIDEO_SIZE, FONT_SIZE, TEXT_COLOR

os.makedirs(OUTPUT_DIR, exist_ok=True)

def descargar_archivo(url, filename):
    r = requests.get(url, stream=True)
    with open(filename, "wb") as f:
        for chunk in r.iter_content(chunk_size=1024):
            f.write(chunk)
    return filename

def generar_video():
    print("🔎 Buscando contenido en tendencia...")
    media_url = fetch_from_pexels("trending", media_type="video") or fetch_from_pixabay("trending", media_type="video")
    if not media_url:
        print("⚠️ No se encontró contenido, intentando con imágenes...")
        media_url = fetch_from_pixabay("trending", media_type="image")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    temp_file = f"temp_{timestamp}.mp4" if media_url.endswith(".mp4") else f"temp_{timestamp}.jpg"
    descargar_archivo(media_url, temp_file)

    if temp_file.endswith(".mp4"):
        base_clip = VideoFileClip(temp_file).subclip(0, min(DURATION, VideoFileClip(temp_file).duration))
    else:
        base_clip = ImageClip(temp_file).set_duration(DURATION)

    base_clip = base_clip.resize(newsize=VIDEO_SIZE)

    texto = generar_texto_tendencia()
    txt_clip = TextClip(txt=texto, fontsize=FONT_SIZE, color=TEXT_COLOR, size=VIDEO_SIZE, method="caption").set_duration(DURATION)

    final_clip = CompositeVideoClip([base_clip, txt_clip.set_position("center")])
    output_path = os.path.join(OUTPUT_DIR, f"video_{timestamp}.mp4")
    final_clip.write_videofile(output_path, fps=24)

    print(f"✅ Video generado: {output_path}")
    os.remove(temp_file)

if __name__ == "__main__":
    while True:
        generar_video()
        print(f"⏳ Esperando {INTERVAL} segundos para el próximo video...")
        time.sleep(INTERVAL)


