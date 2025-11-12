#!/usr/bin/env python3
"""
Asistente de Voz en Español
Backend basado en Chatterbox con Gemini Flash 2.5, Google TTS y Whisper
"""
import sys
import os
from src.utils.config import Config
from src.modules.gemini_client import GeminiClient
from src.modules.text_to_speech import TextToSpeech
from src.modules.speech_to_text import SpeechToText


class VoiceAssistant:
    """Clase principal del asistente de voz"""

    def __init__(self):
        """Inicializa el asistente de voz"""
        print("=" * 60)
        print(f"Inicializando {Config.ASSISTANT_NAME}...")
        print("=" * 60)

        try:
            # Validar configuración
            Config.validate()

            # Inicializar módulos
            print("\n[1/3] Inicializando cliente Gemini...")
            self.gemini = GeminiClient()

            print("[2/3] Inicializando Text-to-Speech...")
            self.tts = TextToSpeech()

            print("[3/3] Inicializando Speech-to-Text (Whisper)...")
            self.stt = SpeechToText()

            print("\n" + "=" * 60)
            print(f"✓ {Config.ASSISTANT_NAME} listo para conversar!")
            print("=" * 60 + "\n")

        except Exception as e:
            print(f"\n✗ Error al inicializar el asistente: {str(e)}")
            sys.exit(1)

    def text_to_text(self, user_input: str) -> str:
        """
        Modo texto a texto: Procesa una pregunta de texto y devuelve respuesta de texto

        Args:
            user_input: Texto de entrada del usuario

        Returns:
            Respuesta del asistente
        """
        print(f"\n👤 Usuario: {user_input}")

        # Obtener respuesta del LLM
        response = self.gemini.chat(user_input)

        print(f"🤖 {Config.ASSISTANT_NAME}: {response}")

        return response

    def text_to_voice(self, user_input: str, play_audio: bool = False) -> tuple[str, str]:
        """
        Modo texto a voz: Procesa una pregunta de texto y devuelve respuesta en voz

        Args:
            user_input: Texto de entrada del usuario
            play_audio: Si se debe reproducir el audio (requiere reproductor)

        Returns:
            Tupla con (texto de respuesta, archivo de audio)
        """
        # Obtener respuesta de texto
        response = self.text_to_text(user_input)

        # Convertir a voz
        print("\n🔊 Generando audio de respuesta...")
        audio_file = self.tts.synthesize(response)

        if play_audio:
            self._play_audio(audio_file)

        return response, audio_file

    def voice_to_text(self, audio_file: str = None, duration: int = 5) -> tuple[str, str]:
        """
        Modo voz a texto: Procesa audio y devuelve respuesta de texto

        Args:
            audio_file: Archivo de audio (opcional, si no se proporciona graba)
            duration: Duración de la grabación en segundos

        Returns:
            Tupla con (pregunta transcrita, respuesta del asistente)
        """
        # Transcribir audio
        if audio_file is None:
            print("\n🎤 Preparando para grabar...")
            transcription, _ = self.stt.record_and_transcribe(duration=duration)
        else:
            transcription = self.stt.transcribe_audio_file(audio_file)

        # Obtener respuesta
        response = self.text_to_text(transcription)

        return transcription, response

    def voice_to_voice(
        self,
        audio_file: str = None,
        duration: int = 5,
        play_audio: bool = False
    ) -> tuple[str, str, str]:
        """
        Modo voz a voz: Procesa audio y devuelve respuesta en voz

        Args:
            audio_file: Archivo de audio (opcional, si no se proporciona graba)
            duration: Duración de la grabación en segundos
            play_audio: Si se debe reproducir el audio de respuesta

        Returns:
            Tupla con (pregunta transcrita, respuesta texto, archivo de audio de respuesta)
        """
        # Transcribir pregunta
        if audio_file is None:
            print("\n🎤 Preparando para grabar tu pregunta...")
            transcription, _ = self.stt.record_and_transcribe(duration=duration)
        else:
            transcription = self.stt.transcribe_audio_file(audio_file)

        print(f"\n👤 Usuario: {transcription}")

        # Obtener respuesta del LLM
        response = self.gemini.chat(transcription)
        print(f"🤖 {Config.ASSISTANT_NAME}: {response}")

        # Convertir respuesta a voz
        print("\n🔊 Generando audio de respuesta...")
        audio_file = self.tts.synthesize(response)

        if play_audio:
            self._play_audio(audio_file)

        return transcription, response, audio_file

    def _play_audio(self, audio_file: str):
        """
        Reproduce un archivo de audio

        Args:
            audio_file: Ruta del archivo de audio
        """
        try:
            # Intentar reproducir con diferentes comandos según el sistema
            if sys.platform == "darwin":  # macOS
                os.system(f"afplay '{audio_file}'")
            elif sys.platform == "linux":  # Linux
                os.system(f"mpg123 '{audio_file}' || ffplay -nodisp -autoexit '{audio_file}'")
            elif sys.platform == "win32":  # Windows
                os.system(f"start '{audio_file}'")
        except Exception as e:
            print(f"No se pudo reproducir el audio automáticamente: {e}")
            print(f"Archivo guardado en: {audio_file}")

    def reset_conversation(self):
        """Reinicia la conversación"""
        self.gemini.reset_conversation()

    def interactive_mode(self):
        """Modo interactivo de consola"""
        print("\n" + "=" * 60)
        print("MODO INTERACTIVO")
        print("=" * 60)
        print("\nComandos disponibles:")
        print("  - Escribe tu pregunta para modo texto")
        print("  - 'voz' o 'v' para grabar audio y recibir respuesta de texto")
        print("  - 'hablar' o 'h' para conversación completa por voz")
        print("  - 'reset' para reiniciar la conversación")
        print("  - 'salir' o 'exit' para terminar")
        print("=" * 60 + "\n")

        while True:
            try:
                user_input = input("\n👤 Tú: ").strip()

                if not user_input:
                    continue

                # Comandos especiales
                if user_input.lower() in ["salir", "exit", "quit"]:
                    print(f"\n¡Hasta luego! Fue un placer asistirte.")
                    break

                elif user_input.lower() == "reset":
                    self.reset_conversation()
                    continue

                elif user_input.lower() in ["voz", "v"]:
                    print("\n🎤 Modo voz a texto activado")
                    print("Duración de grabación: 5 segundos")
                    self.voice_to_text(duration=5)

                elif user_input.lower() in ["hablar", "h"]:
                    print("\n🎤 Modo voz a voz activado")
                    print("Duración de grabación: 5 segundos")
                    self.voice_to_voice(duration=5)

                else:
                    # Modo texto normal
                    self.text_to_text(user_input)

            except KeyboardInterrupt:
                print(f"\n\n¡Hasta luego! Fue un placer asistirte.")
                break
            except Exception as e:
                print(f"\n✗ Error: {str(e)}")


def main():
    """Función principal"""
    # Inicializar asistente
    assistant = VoiceAssistant()

    # Si hay argumentos, procesarlos
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()

        if command == "text":
            # Modo texto a texto
            if len(sys.argv) > 2:
                question = " ".join(sys.argv[2:])
                assistant.text_to_text(question)
            else:
                print("Uso: python main.py text <tu pregunta>")

        elif command == "voice":
            # Modo voz a texto
            duration = int(sys.argv[2]) if len(sys.argv) > 2 else 5
            assistant.voice_to_text(duration=duration)

        elif command == "speak":
            # Modo voz a voz
            duration = int(sys.argv[2]) if len(sys.argv) > 2 else 5
            assistant.voice_to_voice(duration=duration)

        elif command == "interactive":
            # Modo interactivo
            assistant.interactive_mode()

        else:
            print("Comando no reconocido. Usa: text, voice, speak, o interactive")

    else:
        # Modo interactivo por defecto
        assistant.interactive_mode()


if __name__ == "__main__":
    main()
