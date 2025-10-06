import asyncio
import time
from typing import Optional

from .config import settings


class HibikiClient:
    """
    Client Hibiki mock.
    Remplacez par l'appel réel à l'API/SDK Hibiki quand disponible.
    """

    def __init__(self, base_url: Optional[str] = None, api_key: Optional[str] = None) -> None:
        self.base_url = base_url or settings.hibiki_base_url
        self.api_key = api_key or settings.hibiki_api_key

    async def translate_text(self, text: str, source_lang: str, target_lang: str) -> tuple[str, int]:
        start = time.perf_counter()
        # Simulation de latence
        await asyncio.sleep(0.05)
        # MOCK: inversion simple et tag de langue pour indiquer la "traduction"
        translated = f"[{source_lang}->{target_lang}] " + text[::-1]
        latency_ms = int((time.perf_counter() - start) * 1000)
        return translated, latency_ms


client = HibikiClient()


