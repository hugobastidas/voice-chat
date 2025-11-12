"""
Módulo de integración con Google Gemini Flash 2.5
"""
import google.generativeai as genai
from typing import Optional, List, Dict
from src.utils.config import Config


class GeminiClient:
    """Cliente para interactuar con Google Gemini Flash 2.5"""

    def __init__(self):
        """Inicializa el cliente de Gemini"""
        genai.configure(api_key=Config.GEMINI_API_KEY)

        self.model = genai.GenerativeModel(
            model_name=Config.GEMINI_MODEL,
            generation_config={
                "temperature": Config.GEMINI_TEMPERATURE,
                "max_output_tokens": Config.GEMINI_MAX_TOKENS,
            }
        )

        # Historial de conversación
        self.conversation_history: List[Dict[str, str]] = []

        # Contexto del sistema para el asistente de voz en español
        self.system_context = (
            f"Eres {Config.ASSISTANT_NAME}, un asistente de voz inteligente que habla español. "
            "Debes ser conciso, útil y amigable. Responde de manera natural y conversacional. "
            "Tus respuestas serán convertidas a voz, así que evita usar formato markdown, "
            "listas con viñetas o elementos que no se pueden pronunciar fácilmente. "
            "Usa lenguaje claro y directo."
        )

    def chat(self, user_message: str) -> str:
        """
        Envía un mensaje al modelo y obtiene una respuesta

        Args:
            user_message: Mensaje del usuario

        Returns:
            Respuesta generada por el modelo
        """
        try:
            # Agregar mensaje del usuario al historial
            self.conversation_history.append({
                "role": "user",
                "parts": [user_message]
            })

            # Crear el chat con historial
            chat = self.model.start_chat(history=self._format_history())

            # Obtener respuesta
            response = chat.send_message(user_message)
            response_text = response.text

            # Agregar respuesta al historial
            self.conversation_history.append({
                "role": "model",
                "parts": [response_text]
            })

            return response_text

        except Exception as e:
            error_msg = f"Error al comunicarse con Gemini: {str(e)}"
            print(error_msg)
            return "Lo siento, tuve un problema al procesar tu solicitud."

    def _format_history(self) -> List[Dict]:
        """
        Formatea el historial para Gemini

        Returns:
            Historial formateado
        """
        # Si es la primera interacción, incluir el contexto del sistema
        if len(self.conversation_history) <= 1:
            return [{
                "role": "user",
                "parts": [self.system_context]
            }, {
                "role": "model",
                "parts": ["Entendido. Estoy listo para asistirte en español de manera natural y conversacional."]
            }]

        return self.conversation_history[:-1]  # Excluir el último mensaje que se enviará

    def reset_conversation(self):
        """Reinicia el historial de conversación"""
        self.conversation_history = []
        print("Historial de conversación reiniciado.")

    def get_conversation_history(self) -> List[Dict[str, str]]:
        """Obtiene el historial de conversación"""
        return self.conversation_history
