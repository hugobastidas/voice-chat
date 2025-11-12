"""
Módulo de Text-to-Speech usando Google Cloud TTS con voces Neural2
"""
import os
from datetime import datetime
from google.cloud import texttospeech
from src.utils.config import Config


class TextToSpeech:
    """Clase para convertir texto a voz usando Google Cloud TTS"""

    def __init__(self):
        """Inicializa el cliente de Google Cloud TTS"""
        # Configurar credenciales si están disponibles
        if Config.GOOGLE_APPLICATION_CREDENTIALS:
            os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = Config.GOOGLE_APPLICATION_CREDENTIALS

        self.client = texttospeech.TextToSpeechClient()

        # Configuración de voz
        self.voice = texttospeech.VoiceSelectionParams(
            language_code=Config.ASSISTANT_LANGUAGE,
            name=Config.ASSISTANT_VOICE,
        )

        # Configuración de audio
        self.audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.MP3,
            speaking_rate=1.0,  # Velocidad normal
            pitch=0.0,  # Tono normal
        )

        # Crear directorio de salida si no existe
        os.makedirs(Config.OUTPUT_AUDIO_PATH, exist_ok=True)

    def synthesize(self, text: str, output_file: str = None) -> str:
        """
        Convierte texto a voz y guarda el archivo de audio

        Args:
            text: Texto a convertir
            output_file: Ruta del archivo de salida (opcional)

        Returns:
            Ruta del archivo de audio generado
        """
        try:
            # Crear la solicitud de síntesis
            synthesis_input = texttospeech.SynthesisInput(text=text)

            # Realizar la solicitud
            response = self.client.synthesize_speech(
                input=synthesis_input,
                voice=self.voice,
                audio_config=self.audio_config
            )

            # Generar nombre de archivo si no se proporciona
            if output_file is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_file = os.path.join(
                    Config.OUTPUT_AUDIO_PATH,
                    f"response_{timestamp}.mp3"
                )

            # Guardar el audio
            with open(output_file, "wb") as out:
                out.write(response.audio_content)

            print(f"Audio generado: {output_file}")
            return output_file

        except Exception as e:
            error_msg = f"Error al sintetizar voz: {str(e)}"
            print(error_msg)
            raise

    def list_available_voices(self, language_code: str = "es-ES") -> list:
        """
        Lista las voces disponibles para un idioma

        Args:
            language_code: Código del idioma (por defecto es-ES)

        Returns:
            Lista de voces disponibles
        """
        try:
            # Realizar solicitud de voces disponibles
            response = self.client.list_voices(language_code=language_code)

            voices = []
            for voice in response.voices:
                voices.append({
                    "name": voice.name,
                    "gender": texttospeech.SsmlVoiceGender(voice.ssml_gender).name,
                    "languages": voice.language_codes,
                })

            return voices

        except Exception as e:
            print(f"Error al obtener voces: {str(e)}")
            return []

    def set_voice(self, voice_name: str, language_code: str = None):
        """
        Cambia la voz del asistente

        Args:
            voice_name: Nombre de la voz
            language_code: Código del idioma (opcional)
        """
        if language_code is None:
            language_code = Config.ASSISTANT_LANGUAGE

        self.voice = texttospeech.VoiceSelectionParams(
            language_code=language_code,
            name=voice_name,
        )
        print(f"Voz cambiada a: {voice_name}")

    def set_speech_rate(self, rate: float):
        """
        Cambia la velocidad de habla

        Args:
            rate: Velocidad (0.25 a 4.0, donde 1.0 es normal)
        """
        if 0.25 <= rate <= 4.0:
            self.audio_config.speaking_rate = rate
            print(f"Velocidad de habla ajustada a: {rate}")
        else:
            print("La velocidad debe estar entre 0.25 y 4.0")

    def set_pitch(self, pitch: float):
        """
        Cambia el tono de la voz

        Args:
            pitch: Tono (-20.0 a 20.0, donde 0.0 es normal)
        """
        if -20.0 <= pitch <= 20.0:
            self.audio_config.pitch = pitch
            print(f"Tono de voz ajustado a: {pitch}")
        else:
            print("El tono debe estar entre -20.0 y 20.0")
