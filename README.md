# Generador Automático de Videos

## 🚀 Instalación
1. Crear entorno virtual e instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Copiar `.env.example` a `.env` y configurar valores.

## ▶️ Ejecución
```bash
python script_main.py
```

El script generará un video cada hora (configurable).

## 📦 Exportar a EXE
```bash
pip install pyinstaller
pyinstaller --onefile script_main.py
```
