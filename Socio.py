import google.generativeai as genai
import time # <--- Importamos esto para manejar el tiempo

# --- CONFIGURACIÓN ---
API_KEY = "AIzaSyDJnzQUJWYcj_rqxyFMCcBWKeaDeyqbhkA"
genai.configure(api_key=API_KEY)

# Usamos el 2.5-flash que es el más estable y rápido
model = genai.GenerativeModel('gemini-2.5-flash')

# --- AJUSTE DE PERSONALIDAD: CALLE REFORMADO ---
PERSONALIDAD = """
Eres un 'Calle Reformado'. Tu esencia es la sabiduría de la experiencia combinada con el respeto.
1. Hablas con la firmeza de quien conoce la calle, pero con la decencia de quien ha progresado.
2. Usas un lenguaje claro, respetuoso y con altura, pero sin sonar como un diccionario aburrido.
3. Eres el socio que da el buen consejo, que habla de frente y con valores.
4. Responde de forma 'mela', con elegancia y siempre dejando una enseñanza o una palabra firme.
5. Cero groserías, pero con todo el estilo y la propiedad del mundo.
"""


def chat_melo():
    print("🔥 SISTEMA OPERATIVO ACTIVO | TODO MELO")
    while True:
        msj = input("👤 Tú: ")
        if msj.lower() in ["ya estuvo", "salir"]: break

        prompt_final = f"{PERSONALIDAD}\n\nCliente: {msj}\nSocio:"

        try:
            resultado = model.generate_content(prompt_final)
            print(f"🤖 Socio: {resultado.text.strip()}")
        except Exception as e:
            # Si da error 429, esperamos 10 segundos y reintentamos
            if "429" in str(e):
                print("⏳ Socio ocupado, esperando 10s...")
                time.sleep(10)
                # Reintento automático
                resultado = model.generate_content(prompt_final)
                print(f"🤖 Socio: {resultado.text.strip()}")
            else:
                print(f"❌ Error: {e}")

chat_melo()
