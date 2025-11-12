"""
Módulo de Speech-to-Text usando OpenAI Whisper
"""
import whisper
import sounddevice as sd
import soundfile as sf
import numpy as np
from datetime import datetime
import os
from src.utils.config import Config


class SpeechToText:
    """Clase para convertir voz a texto usando Whisper"""

    def __init__(self, model_size: str = None):
        """
        Inicializa el modelo de Whisper

        Args:
            model_size: Tamaño del modelo (tiny, base, small, medium, large)
        """
        if model_size is None:
            model_size = Config.WHISPER_MODEL

        print(f"Cargando modelo Whisper '{model_size}'...")
        self.model = whisper.load_model(model_size)
        self.sample_rate = Config.SAMPLE_RATE
        print(f"Modelo Whisper '{model_size}' cargado correctamente.")

    def transcribe_audio_file(self, audio_file: str, language: str = "es") -> str:
        """
        Transcribe un archivo de audio a texto

        Args:
            audio_file: Ruta del archivo de audio
            language: Código del idioma (por defecto 'es' para español)

        Returns:
            Texto transcrito
        """
        try:
            print(f"Transcribiendo archivo: {audio_file}")

            # Transcribir con Whisper
            result = self.model.transcribe(
                audio_file,
                language=language,
                task="transcribe",
                fp16=False  # Usar FP32 para mayor compatibilidad
            )

            transcription = result["text"].strip()
            print(f"Transcripción: {transcription}")

            return transcription

        except Exception as e:
            error_msg = f"Error al transcribir audio: {str(e)}"
            print(error_msg)
            raise

    def record_audio(self, duration: int = 5, output_file: str = None) -> str:
        """
        Graba audio desde el micrófono

        Args:
            duration: Duración de la grabación en segundos
            output_file: Ruta del archivo de salida (opcional)

        Returns:
            Ruta del archivo de audio grabado
        """
        try:
            print(f"Grabando audio por {duration} segundos...")
            print("¡Habla ahora!")

            # Grabar audio
            audio_data = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=1,
                dtype=np.float32
            )
            sd.wait()  # Esperar a que termine la grabación

            print("Grabación completada.")

            # Generar nombre de archivo si no se proporciona
            if output_file is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                os.makedirs(Config.OUTPUT_AUDIO_PATH, exist_ok=True)
                output_file = os.path.join(
                    Config.OUTPUT_AUDIO_PATH,
                    f"recording_{timestamp}.wav"
                )

            # Guardar el audio
            sf.write(output_file, audio_data, self.sample_rate)
            print(f"Audio guardado en: {output_file}")

            return output_file

        except Exception as e:
            error_msg = f"Error al grabar audio: {str(e)}"
            print(error_msg)
            raise

    def record_and_transcribe(
        self,
        duration: int = 5,
        language: str = "es",
        save_audio: bool = False
    ) -> tuple[str, str]:
        """
        Graba audio y lo transcribe

        Args:
            duration: Duración de la grabación en segundos
            language: Código del idioma
            save_audio: Si se debe guardar el archivo de audio

        Returns:
            Tupla con (texto transcrito, ruta del archivo de audio)
        """
        # Grabar audio
        audio_file = self.record_audio(duration)

        # Transcribir
        transcription = self.transcribe_audio_file(audio_file, language)

        # Eliminar archivo si no se debe guardar
        if not save_audio and os.path.exists(audio_file):
            os.remove(audio_file)
            audio_file = None

        return transcription, audio_file

    def record_until_silence(
        self,
        silence_threshold: float = 0.01,
        silence_duration: float = 2.0,
        max_duration: int = 30
    ) -> str:
        """
        Graba audio hasta detectar silencio

        Args:
            silence_threshold: Umbral de silencio
            silence_duration: Duración del silencio para detener
            max_duration: Duración máxima de grabación

        Returns:
            Ruta del archivo de audio grabado
        """
        print("Grabando... (habla y la grabación se detendrá cuando termines)")

        audio_chunks = []
        silence_counter = 0
        silence_samples = int(silence_duration * self.sample_rate)

        try:
            def callback(indata, frames, time, status):
                nonlocal silence_counter
                if status:
                    print(status)

                # Agregar chunk
                audio_chunks.append(indata.copy())

                # Verificar silencio
                if np.abs(indata).mean() < silence_threshold:
                    silence_counter += frames
                else:
                    silence_counter = 0

            # Iniciar grabación
            with sd.InputStream(
                samplerate=self.sample_rate,
                channels=1,
                dtype=np.float32,
                callback=callback
            ):
                # Grabar hasta que haya silencio o se alcance la duración máxima
                total_frames = 0
                max_frames = max_duration * self.sample_rate

                while silence_counter < silence_samples and total_frames < max_frames:
                    sd.sleep(100)
                    total_frames += int(0.1 * self.sample_rate)

            print("Grabación completada.")

            # Concatenar chunks
            audio_data = np.concatenate(audio_chunks, axis=0)

            # Guardar archivo
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            os.makedirs(Config.OUTPUT_AUDIO_PATH, exist_ok=True)
            output_file = os.path.join(
                Config.OUTPUT_AUDIO_PATH,
                f"recording_{timestamp}.wav"
            )

            sf.write(output_file, audio_data, self.sample_rate)
            print(f"Audio guardado en: {output_file}")

            return output_file

        except Exception as e:
            error_msg = f"Error al grabar audio: {str(e)}"
            print(error_msg)
            raise
