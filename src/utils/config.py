"""
Módulo de configuración para cargar variables de entorno
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()


class Config:
    """Clase de configuración para el asistente de voz"""

    # API Keys
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GOOGLE_APPLICATION_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

    # Configuración del Asistente
    ASSISTANT_NAME = os.getenv("ASSISTANT_NAME", "Asistente")
    ASSISTANT_LANGUAGE = os.getenv("ASSISTANT_LANGUAGE", "es-ES")
    ASSISTANT_VOICE = os.getenv("ASSISTANT_VOICE", "es-ES-Neural2-A")

    # Configuración de Gemini
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp")
    GEMINI_TEMPERATURE = float(os.getenv("GEMINI_TEMPERATURE", "0.7"))
    GEMINI_MAX_TOKENS = int(os.getenv("GEMINI_MAX_TOKENS", "2048"))

    # Configuración de Audio
    SAMPLE_RATE = int(os.getenv("SAMPLE_RATE", "16000"))
    AUDIO_FORMAT = os.getenv("AUDIO_FORMAT", "wav")
    OUTPUT_AUDIO_PATH = os.getenv("OUTPUT_AUDIO_PATH", "output/audio")

    # Configuración de Whisper
    WHISPER_MODEL = os.getenv("WHISPER_MODEL", "base")

    @classmethod
    def validate(cls):
        """Valida que las configuraciones necesarias estén presentes"""
        errors = []

        if not cls.GEMINI_API_KEY:
            errors.append("GEMINI_API_KEY no está configurada")

        if errors:
            raise ValueError(f"Errores de configuración: {', '.join(errors)}")

        return True
