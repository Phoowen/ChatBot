# test_dotenv.py
import os
print("=" * 50)
print("🔍 TEST: Verificando .env y dotenv")
print("=" * 50)

# 1. Verificar si dotenv está instalado
try:
    import dotenv
    print(f"✅ python-dotenv versión: {dotenv.__version__}")
except ImportError:
    print("❌ python-dotenv NO instalado")
    print("Ejecuta: pip install python-dotenv")
    exit()

# 2. Verificar si .env existe
if os.path.exists(".env"):
    print("✅ Archivo .env encontrado")
    with open(".env", "r") as f:
        content = f.read().strip()
        print(f"📄 Contenido: {content}")
else:
    print("❌ Archivo .env NO encontrado")
    print("Asegúrate de que esté en la misma carpeta que este script")

# 3. Probar a cargar variables
from dotenv import load_dotenv
load_dotenv()

token = os.getenv("BOT_TOKEN")
if token:
    print(f"✅ Token leído correctamente: {token[:20]}...")
    print(f"📏 Longitud del token: {len(token)} caracteres")
else:
    print("❌ NO se pudo leer BOT_TOKEN")
    print("Posibles problemas:")
    print("1. El archivo .env tiene espacios extra")
    print("2. Formato incorrecto (debe ser: BOT_TOKEN=valor)")
    print("3. El archivo está guardado con encoding incorrecto")

print("=" * 50)