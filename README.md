# Encadenamiento-adelante-atr-s-interfaz-de-voz-Insignia-MCP
### Sofia Galilea Morales Bejarano

### Insignia de curso Clude posteada en Linkedin:
## www.linkedin.com/in/sofia-galilea-morales-bejarano-954b10322
### Link del post: https://www.linkedin.com/in/sofia-galilea-morales-bejarano-954b10322/?trk=public-profile-join-page

# Motor de Inferencia - 3er Parcial Sistema Experto de Compras

Este proyecto extiende el motor de inferencia lógico agregando encadenamiento hacia adelante,encadenamiento hacia atrás e interfaz de voz en español, aplicado a un dominio de decisión de compras 

## Requisitos e Instalación
1. Tener instalado **Python 3.8 o superior**.
2. Instalar las librerías de reconocimiento y síntesis de voz:
```bash
pip install SpeechRecognition pyttsx3 pyaudio
```

## Cómo ejecutar
```bash
python "motor inferencia.py"
```

## Cómo usar las funcionalidades

### 1. Encadenamiento hacia ADELANTE (Opción 1)
* A partir de los hechos iniciales (`ya me pagaron`, `es fin de semana`, `hay descuentos`), el motor evalúa todas las reglas disponibles y dispara en orden las que se cumplen hasta deducir todo el conocimiento posible (`tengo dinero` → `voy a la plaza` → `voy de compras` → `compro ropa nueva`).
* Muestra en pantalla y lee en voz alta el orden exacto en que se dispara cada regla.

### 2. Encadenamiento hacia ATRÁS (Opciones 2 y 3)
* Permite consultar si una meta es demostrable (por ejemplo: `voy de compras` o `compro ropa nueva`).
* **Opción 2:** Se escribe la meta por teclado.
* **Opción 3:** Se dicta la meta por micrófono.
* El sistema retrocede buscando las reglas y submetas necesarias hasta comprobar si la meta es verdadera o falsa, explicándolo en consola y por voz.

### 3. Interfaz de Voz (Opciones 3 y 4)
* **Entrada por voz (`SpeechRecognition`):** Permite dictar metas para demostrar (Opción 3) o agregar nuevos hechos a la base de conocimiento mediante el micrófono (Opción 4, ej. *"tengo tarjeta"*).
* **Salida por voz (`pyttsx3`):** El sistema narra en tiempo real las reglas disparadas, los hechos agregados y los resultados finales.
