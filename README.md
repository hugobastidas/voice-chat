# Asistente de Voz en Español

Backend de asistente de voz basado en Chatterbox que integra:
- **Gemini Flash 2.5** como LLM
- **Google Cloud Text-to-Speech** con voces Neural2 (las más realistas en español)
- **OpenAI Whisper** para reconocimiento de voz

## Características

- Conversación en español con voz ultra-realista
- Múltiples modos de interacción: texto a texto, texto a voz, voz a texto, y voz a voz
- Historial de conversación contextual
- Grabación de audio con detección de duración
- Configuración flexible mediante variables de entorno

## Requisitos Previos

- Python 3.11+
- pipenv
- Micrófono (para entrada de voz)
- Altavoces o audífonos (para salida de voz)

### APIs Necesarias

1. **Google Gemini API**
   - Crear cuenta en [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Obtener API key

2. **Google Cloud Text-to-Speech** (opcional pero recomendado)
   - Crear proyecto en [Google Cloud Console](https://console.cloud.google.com)
   - Habilitar Text-to-Speech API
   - Crear credenciales (archivo JSON)

## Instalación

### 1. Clonar el repositorio

```bash
git clone <tu-repositorio>
cd voice-chat
```

### 2. Instalar dependencias con pipenv

```bash
pipenv install
```

### 3. Configurar variables de entorno

Copia el archivo de ejemplo y configura tus credenciales:

```bash
cp .env.example .env
```

Edita `.env` con tus datos:

```env
# API Keys
GEMINI_API_KEY=tu_api_key_de_gemini_aqui
GOOGLE_APPLICATION_CREDENTIALS=/ruta/a/tus/credenciales-google-cloud.json

# Configuración del Asistente
ASSISTANT_NAME=Asistente
ASSISTANT_LANGUAGE=es-ES
ASSISTANT_VOICE=es-ES-Neural2-A

# Voces disponibles en español:
# - es-ES-Neural2-A (Femenina)
# - es-ES-Neural2-B (Masculina)
# - es-ES-Neural2-C (Femenina)
# - es-ES-Neural2-D (Femenina)
# - es-ES-Neural2-E (Femenina)
# - es-ES-Neural2-F (Masculina)

# Configuración de Gemini
GEMINI_MODEL=gemini-2.0-flash-exp
GEMINI_TEMPERATURE=0.7
GEMINI_MAX_TOKENS=2048

# Configuración de Whisper
WHISPER_MODEL=base
# Opciones: tiny, base, small, medium, large
# (mayor = mejor calidad pero más lento)
```

### 4. Activar el entorno virtual

```bash
pipenv shell
```

## Uso

### Modo Interactivo (Recomendado)

Ejecuta el asistente en modo interactivo:

```bash
python main.py
```

O explícitamente:

```bash
python main.py interactive
```

Comandos en modo interactivo:
- **Texto normal**: Escribe tu pregunta para conversación texto a texto
- **`voz` o `v`**: Graba tu voz (5 segundos) y recibe respuesta de texto
- **`hablar` o `h`**: Graba tu voz (5 segundos) y recibe respuesta en audio
- **`reset`**: Reinicia el historial de conversación
- **`salir` o `exit`**: Termina el programa

### Modo Texto a Texto

```bash
python main.py text "¿Cuál es la capital de España?"
```

### Modo Voz a Texto

Graba tu voz por 5 segundos (por defecto):

```bash
python main.py voice
```

Especificar duración de grabación:

```bash
python main.py voice 10
```

### Modo Voz a Voz

Conversación completa por voz:

```bash
python main.py speak
```

Con duración personalizada:

```bash
python main.py speak 8
```

## Uso Programático

Puedes importar y usar el asistente en tu propio código:

```python
from main import VoiceAssistant

# Inicializar asistente
assistant = VoiceAssistant()

# Modo texto a texto
response = assistant.text_to_text("Hola, ¿cómo estás?")

# Modo texto a voz
response, audio_file = assistant.text_to_voice("Cuéntame un chiste")

# Modo voz a texto (graba 5 segundos)
question, response = assistant.voice_to_text(duration=5)

# Modo voz a voz completo
question, response, audio_file = assistant.voice_to_voice(duration=5)

# Reiniciar conversación
assistant.reset_conversation()
```

## Estructura del Proyecto

```
voice-chat/
├── main.py                 # Aplicación principal
├── Pipfile                 # Dependencias
├── .env                    # Variables de entorno (no incluido en git)
├── .env.example            # Plantilla de variables
├── src/
│   ├── modules/
│   │   ├── gemini_client.py      # Cliente de Gemini Flash 2.5
│   │   ├── text_to_speech.py     # Google Cloud TTS
│   │   └── speech_to_text.py     # OpenAI Whisper
│   └── utils/
│       └── config.py              # Configuración
├── output/
│   └── audio/              # Archivos de audio generados
└── tests/                  # Tests (futuro)
```

## Voces Disponibles

El sistema usa voces Neural2 de Google Cloud, las más realistas disponibles:

### Español (España)
- `es-ES-Neural2-A` - Femenina
- `es-ES-Neural2-B` - Masculina
- `es-ES-Neural2-C` - Femenina
- `es-ES-Neural2-D` - Femenina
- `es-ES-Neural2-E` - Femenina
- `es-ES-Neural2-F` - Masculina

### Español (Latinoamérica)
- `es-US-Neural2-A` - Femenina
- `es-US-Neural2-B` - Masculina
- `es-US-Neural2-C` - Masculina

Cambia la voz en tu archivo `.env` con la variable `ASSISTANT_VOICE`.

## Modelos de Whisper

Whisper ofrece varios tamaños de modelo:

| Modelo | Tamaño | Velocidad | Calidad | Memoria RAM |
|--------|--------|-----------|---------|-------------|
| tiny   | 39 MB  | Muy rápido| Básica  | ~1 GB       |
| base   | 74 MB  | Rápido    | Buena   | ~1 GB       |
| small  | 244 MB | Moderado  | Muy buena| ~2 GB      |
| medium | 769 MB | Lento     | Excelente| ~5 GB      |
| large  | 1550 MB| Muy lento | Máxima  | ~10 GB      |

Para uso interactivo, se recomienda `base` o `small`.

## Solución de Problemas

### Error: "GEMINI_API_KEY no está configurada"

Asegúrate de que tu archivo `.env` existe y contiene tu API key de Gemini.

### Error con Google Cloud TTS

Si no tienes credenciales de Google Cloud, el TTS no funcionará. Puedes:
1. Crear credenciales en Google Cloud Console
2. Usar una alternativa como pyttsx3 (offline pero menos realista)

### Problemas con el micrófono

Si no puede acceder al micrófono:
- **Linux**: Instala `portaudio19-dev`
  ```bash
  sudo apt-get install portaudio19-dev
  ```
- **macOS**: Otorga permisos de micrófono a la terminal
- **Windows**: Verifica permisos en Configuración > Privacidad

### Whisper es muy lento

Usa un modelo más pequeño en tu `.env`:
```env
WHISPER_MODEL=tiny
```

## Mejoras Futuras

- [ ] Detección automática de fin de habla
- [ ] Streaming de audio en tiempo real
- [ ] Soporte para múltiples idiomas
- [ ] Interfaz web con WebRTC
- [ ] Personalización de la personalidad del asistente
- [ ] Caché de respuestas frecuentes
- [ ] Análisis de sentimiento

## Contribuir

Las contribuciones son bienvenidas. Por favor:
1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

MIT License - ver archivo LICENSE para más detalles

## Créditos

- **Gemini Flash 2.5** - Google AI
- **Whisper** - OpenAI
- **Google Cloud Text-to-Speech** - Google Cloud
- Inspirado en **Chatterbox**

## Soporte

Para problemas, preguntas o sugerencias, abre un issue en GitHub.
