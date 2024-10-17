import tempfile
from openai import OpenAI
from app.settings import LLMSettings



class TextToSpeechService:

    def __init__(self, settings: LLMSettings):

        self.client = OpenAI(api_key=settings.api_key)  # Initialize OpenAI client using LLMSettings

    def convert_to_audio(self, text: str) -> str:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
            temp_file_path = temp_file.name

        # Call OpenAI's TTS API
        response = self.client.audio.speech.create(
            model="tts-1",  # Specify the TTS model
            voice="alloy",     # Choose the appropriate voice
            input=text
        )

        # Save the response to the temporary file
        response.stream_to_file(temp_file_path)

        return temp_file_path
