import speech_recognition as sr
import pyttsx3

# --- CONFIGURACIÓN DE VOZ ---
engine = pyttsx3.init()
engine.setProperty('rate', 160)  # Velocidad de habla

def hablar(texto):
    print(f"[SISTEMA]: {texto}")
    engine.say(texto)
    engine.runAndWait()

def escuchar():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Escuchando... (habla claro)")
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=7)
            texto = r.recognize_google(audio, language="es-MX")
            print(f"[TÚ DIJISTE]: {texto}")
            return texto.lower()
        except Exception as e:
            hablar("No te escuché bien, intenta escribirlo o repite.")
            return ""

# --- BASE DE CONOCIMIENTO (EJEMPLO LISTO PARA USAR) ---
# Formato de regla: {"id": "R1", "si": ["hecho1", "hecho2"], "entonces": "conclusion"}
reglas = [
    {"id": "R1", "si": ["es dia laboral", "no estoy enfermo"], "entonces": "tengo que trabajar"},
    {"id": "R2", "si": ["tengo que trabajar", "tengo transporte"], "entonces": "voy a trabajar"},
    {"id": "R3", "si": ["hay camion"], "entonces": "tengo transporte"},
    {"id": "R4", "si": ["voy a trabajar"], "entonces": "gano dinero"}
]

hechos = ["es dia laboral", "no estoy enfermo", "hay camion"]

# --- 1. ENCADENAMIENTO HACIA ADELANTE ---
def encadenamiento_adelante():
    hablar("Iniciando encadenamiento hacia adelante.")
    base_hechos = list(hechos)
    reglas_usadas = []
    cambio = True

    print("\n--- TRAZA DE ENCADENAMIENTO HACIA ADELANTE ---")
    print(f"Hechos iniciales: {base_hechos}\n")

    while cambio:
        cambio = False
        for r in reglas:
            if r["id"] not in reglas_usadas:
                # Verificar si todas las condiciones están en los hechos
                if all(condicion in base_hechos for condicion in r["si"]):
                    reglas_usadas.append(r["id"])
                    if r["entonces"] not in base_hechos:
                        base_hechos.append(r["entonces"])
                        mensaje = f"{r['id']} se dispara porque {', '.join(r['si'])} es Verdadero -> {r['entonces']} = Verdadero"
                        hablar(mensaje)
                        cambio = True

    print(f"\nHechos finales deducidos: {base_hechos}")
    hablar("Deducción completada.")

# --- 2. ENCADENAMIENTO HACIA ATRÁS ---
def demostrar_meta(meta, nivel=0):
    indent = "  " * nivel
    if meta in hechos:
        print(f"{indent}✔ '{meta}' ya es un hecho conocido (Verdadero).")
        return True

    for r in reglas:
        if r["entonces"] == meta:
            print(f"{indent}🔍 Intentando demostrar '{meta}' usando {r['id']} (requiere: {r['si']})")
            if all(demostrar_meta(submeta, nivel + 1) for submeta in r["si"]):
                print(f"{indent}✅ {r['id']} comprobada -> '{meta}' es VERDADERO.")
                return True

    print(f"{indent}❌ No se pudo demostrar '{meta}'.")
    return False

def encadenamiento_atras(meta):
    hablar(f"Buscando demostrar la meta: {meta}")
    print(f"\n--- TRAZA DE ENCADENAMIENTO HACIA ATRÁS (META: {meta}) ---")
    resultado = demostrar_meta(meta)
    if resultado:
        hablar(f"Sí, se puede demostrar que {meta}.")
    else:
        hablar(f"No, no hay suficiente información para demostrar que {meta}.")

# --- MENÚ PRINCIPAL (VOZ Y TEXTO) ---
def menu():
    hablar("Motor de inferencia iniciado.")
    while True:
        print("\n=========================================")
        print("1. Encadenamiento hacia ADELANTE")
        print("2. Encadenamiento hacia ATRÁS (por texto)")
        print("3. Encadenamiento hacia ATRÁS (por VOZ)")
        print("4. Agregar hecho por VOZ (ej. 'está lloviendo')")
        print("5. Salir")
        print("=========================================")
        
        opcion = input("Elige una opción (1-5): ")

        if opcion == "1":
            encadenamiento_adelante()
        elif opcion == "2":
            meta = input("Escribe la meta a demostrar (ej. voy a trabajar): ").lower().strip()
            encadenamiento_atras(meta)
        elif opcion == "3":
            hablar("Dime la meta que quieres comprobar. Por ejemplo: voy a trabajar.")
            meta_voz = escuchar()
            if meta_voz:
                # Limpiar palabras comunes de pregunta
                meta_limpia = meta_voz.replace("¿", "").replace("?", "").strip()
                encadenamiento_atras(meta_limpia)
        elif opcion == "4":
            hablar("Dicta el nuevo hecho.")
            nuevo_hecho = escuchar()
            if nuevo_hecho and nuevo_hecho not in hechos:
                hechos.append(nuevo_hecho)
                hablar(f"Hecho agregado: {nuevo_hecho}")
        elif opcion == "5":
            hablar("Saliendo del sistema.")
            break

if __name__ == "__main__":
    menu()

