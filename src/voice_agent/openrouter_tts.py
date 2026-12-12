"""Stream OpenRouter's mono PCM speech into Pipecat audio frames."""

from __future__ import annotations

from collections.abc import AsyncGenerator

import httpx
from pipecat.frames.frames import ErrorFrame, Frame, TTSAudioRawFrame
from pipecat.services.settings import TTSSettings
from pipecat.services.tts_service import TTSService

from .config import OPENROUTER_BASE_URL

PCM_RATE = 24_000
PCM_CHUNK_BYTES = PCM_RATE * 2 // 10


class OpenRouterTTSService(TTSService):
    def __init__(self, *, api_key: str, model: str, voice: str, speed: float, language: str):
        super().__init__(
            settings=TTSSettings(model=model, voice=voice, language=None),
            sample_rate=PCM_RATE,
            push_start_frame=True,
            push_stop_frames=True,
        )
        self._speed = speed
        self._language = language.split("-", 1)[0]
        self._client = httpx.AsyncClient(
            base_url=OPENROUTER_BASE_URL,
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=30,
        )

    def can_generate_metrics(self) -> bool:
        return True

    async def cleanup(self):
        await super().cleanup()
        await self._client.aclose()

    async def run_tts(self, text: str, context_id: str) -> AsyncGenerator[Frame, None]:
        payload = {
            "model": self._settings.model,
            "voice": self._settings.voice,
            "input": text,
            "speed": self._speed,
            "response_format": "pcm",
        }
        if str(self._settings.model).startswith("elevenlabs/"):
            payload["provider"] = {"options": {"elevenlabs": {"language_code": self._language}}}
        try:
            async with self._client.stream("POST", "audio/speech", json=payload) as response:
                response.raise_for_status()
                content_type = response.headers.get("content-type", "")
                if content_type.split(";", 1)[0].strip().lower() != "audio/pcm":
                    yield ErrorFrame(error="OpenRouter TTS did not return PCM audio")
                    return
                await self.start_tts_usage_metrics(text)
                async for chunk in response.aiter_bytes(PCM_CHUNK_BYTES):
                    await self.stop_ttfb_metrics()
                    yield TTSAudioRawFrame(chunk, PCM_RATE, 1, context_id=context_id)
        except httpx.HTTPStatusError as exc:
            yield ErrorFrame(error=f"OpenRouter TTS returned HTTP {exc.response.status_code}")
        except httpx.RequestError as exc:
            yield ErrorFrame(error=f"OpenRouter TTS connection failed ({type(exc).__name__})")
