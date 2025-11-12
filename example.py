#!/usr/bin/env python3
"""
Ejemplos de uso del asistente de voz
"""
from main import VoiceAssistant


def ejemplo_texto_a_texto():
    """Ejemplo de conversación texto a texto"""
    print("\n" + "=" * 60)
    print("EJEMPLO 1: Texto a Texto")
    print("=" * 60)

    assistant = VoiceAssistant()

    # Primera pregunta
    assistant.text_to_text("Hola, ¿cómo estás?")

    # Segunda pregunta (con contexto)
    assistant.text_to_text("¿Cuál es la capital de España?")

    # Tercera pregunta (recordando contexto)
    assistant.text_to_text("¿Cuántos habitantes tiene?")


def ejemplo_texto_a_voz():
    """Ejemplo de conversación texto a voz"""
    print("\n" + "=" * 60)
    print("EJEMPLO 2: Texto a Voz")
    print("=" * 60)

    assistant = VoiceAssistant()

    # Hacer pregunta y obtener audio
    pregunta = "Cuéntame un chiste corto"
    response, audio_file = assistant.text_to_voice(pregunta)

    print(f"\nArchivo de audio generado: {audio_file}")


def ejemplo_voz_a_texto():
    """Ejemplo de conversación voz a texto"""
    print("\n" + "=" * 60)
    print("EJEMPLO 3: Voz a Texto")
    print("=" * 60)

    assistant = VoiceAssistant()

    # Grabar y transcribir
    print("\nPrepárate para hablar en 3... 2... 1...")
    question, response = assistant.voice_to_text(duration=5)

    print(f"\nTu pregunta: {question}")
    print(f"Respuesta: {response}")


def ejemplo_voz_a_voz():
    """Ejemplo de conversación voz a voz completa"""
    print("\n" + "=" * 60)
    print("EJEMPLO 4: Voz a Voz (Conversación Natural)")
    print("=" * 60)

    assistant = VoiceAssistant()

    # Conversación completa por voz
    print("\nPrepárate para hablar en 3... 2... 1...")
    question, response, audio_file = assistant.voice_to_voice(duration=5)

    print(f"\nTu pregunta: {question}")
    print(f"Respuesta: {response}")
    print(f"Audio de respuesta: {audio_file}")


def ejemplo_conversacion_contextual():
    """Ejemplo de conversación con contexto"""
    print("\n" + "=" * 60)
    print("EJEMPLO 5: Conversación Contextual")
    print("=" * 60)

    assistant = VoiceAssistant()

    # Serie de preguntas relacionadas
    preguntas = [
        "¿Quién escribió Don Quijote?",
        "¿En qué año se publicó?",
        "¿Cuál es su obra más famosa?",
        "Háblame más sobre él",
    ]

    for pregunta in preguntas:
        assistant.text_to_text(pregunta)
        print()  # Línea en blanco

    # Reiniciar y hacer pregunta sin contexto
    assistant.reset_conversation()
    assistant.text_to_text("¿De quién estábamos hablando?")


if __name__ == "__main__":
    import sys

    ejemplos = {
        "1": ejemplo_texto_a_texto,
        "2": ejemplo_texto_a_voz,
        "3": ejemplo_voz_a_texto,
        "4": ejemplo_voz_a_voz,
        "5": ejemplo_conversacion_contextual,
    }

    if len(sys.argv) > 1:
        ejemplo_num = sys.argv[1]
        if ejemplo_num in ejemplos:
            ejemplos[ejemplo_num]()
        else:
            print(f"Ejemplo '{ejemplo_num}' no encontrado")
            print(f"Ejemplos disponibles: {', '.join(ejemplos.keys())}")
    else:
        print("\nEjemplos disponibles:")
        print("  python example.py 1  - Texto a Texto")
        print("  python example.py 2  - Texto a Voz")
        print("  python example.py 3  - Voz a Texto (requiere micrófono)")
        print("  python example.py 4  - Voz a Voz (requiere micrófono)")
        print("  python example.py 5  - Conversación Contextual")
        print("\nEjecutando ejemplo 1 por defecto...\n")
        ejemplo_texto_a_texto()
