from fastapi import HTTPException, status
from youtube_transcript_api import YouTubeTranscriptApi

TIME_RANGE = 30


class YoutubeTranscriptService:
    def get_transcript(self, video_url: str, time: int | None = None) -> str:
        segments = self._get_transcript(video_url)
        if time:
            start_time = time - TIME_RANGE
            end_time = time + TIME_RANGE
            segments = [seg for seg in segments if start_time <= seg["start"] + seg["duration"] <= end_time]
        combined_text = "\n".join([seg["text"] for seg in segments])
        return combined_text
    

    def _get_transcript(self, video_url: str):
        video_id = str(video_url.split("=")[-1])
        available_languages = YouTubeTranscriptApi.list_transcripts(video_id)
        auto_generated_transcript = next((lang for lang in available_languages if lang.is_generated), None)
        if auto_generated_transcript is None:
            raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "No transcript for this video")
        
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=[auto_generated_transcript.language_code])
        return transcript