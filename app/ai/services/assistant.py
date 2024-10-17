from openai import AsyncOpenAI
from app.settings import LLMSettings
from typing import AsyncGenerator

class AssistantService:
    def __init__(self, settings: LLMSettings) -> None:
        self.client = AsyncOpenAI(
            api_key=settings.api_key,
            base_url=settings.base_url,
        )
        self.model = settings.model

    async def create_thread(self) -> str:
        thread = await self.client.beta.threads.create()  # Add await here
        return thread.id

    async def stream_response(self, thread_id: str, video_transcript, message) -> AsyncGenerator[str, None]:

        combined_content = f"{message.content}\n\nTranscript:\n{video_transcript}"

        try:
            await self.client.beta.threads.messages.create(thread_id=thread_id, role=message.sender, content=combined_content)

            async with self.client.beta.threads.runs.stream(
                thread_id=thread_id,
                assistant_id="asst_VIGL4XYk5cLpDvokAuUoqpdU",
                instructions="Be helpful in answering user questions. Return response in proper Markdown format.",
            ) as stream:
                async for chunk in stream.text_deltas:
                    yield chunk

        except Exception as e:
            print(f"[Backend] Error during OpenAI API interaction: {e}")
            yield "[Backend] An error occurred, please try again later."
