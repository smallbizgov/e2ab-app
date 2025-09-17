from typing import List, Dict, Optional, Sequence
from google.cloud import texttospeech


class GoogleTTSProvider:
    """
    Google-only TTS provider (MVP):
    - Lists voices filtered to English-only by default (en-*)
    - Supports filtering by engines (neural2/wavenet/standard), locales, and gender
    - Synthesizes audio with basic config (MP3, rate, pitch, volume)
    """

    def __init__(self) -> None:
        self.client = texttospeech.TextToSpeechClient()

    def list_voices(
        self,
        *,
        language_prefix: str = "en",            # MVP: English-only via en-*
        engines: Optional[Sequence[str]] = None, # e.g., ["neural2", "wavenet", "standard"]
        locales: Optional[Sequence[str]] = None, # e.g., ["en-US", "en-GB"]
        gender: Optional[str] = None,            # "MALE" | "FEMALE" | "NEUTRAL"
    ) -> List[Dict]:
        response = self.client.list_voices()

        # Normalize filters
        engines_set = {e.lower() for e in engines} if engines else None
        locales_set = {l.lower() for l in locales} if locales else None
        gender_val = gender.upper() if gender else None

        voices: List[Dict] = []
        for v in response.voices:
            voice_gender_name = texttospeech.SsmlVoiceGender(v.ssml_gender).name

            # Filter by gender
            if gender_val and voice_gender_name != gender_val:
                continue

            # Filter by locales or language prefix
            lc_lower = [code.lower() for code in v.language_codes]
            if locales_set:
                if not any(code in locales_set for code in lc_lower):
                    continue
            else:
                # Default English-only filter via prefix
                if not any(code.startswith(language_prefix.lower()) for code in lc_lower):
                    continue

            # Determine engine from name
            name_lower = (v.name or "").lower()
            if "neural2" in name_lower:
                engine = "neural2"
            elif "wavenet" in name_lower:
                engine = "wavenet"
            else:
                engine = "standard"

            # Filter by engine
            if engines_set and engine not in engines_set:
                continue

            voices.append({
                "name": v.name,
                "language_codes": list(v.language_codes),
                "ssml_gender": voice_gender_name,
                "natural_sample_rate_hertz": getattr(v, "natural_sample_rate_hertz", None),
                "engine": engine,
            })

        return voices

    def synthesize(
        self,
        *,
        text: str,
        voice_name: str,
        audio_encoding: str = "MP3",  # MP3 | LINEAR16 | OGG_OPUS, etc.
        speaking_rate: float = 1.0,
        pitch: float = 0.0,
        volume_gain_db: float = 0.0,
    ) -> bytes:
        """
        Synthesize speech using Google Cloud TTS.
        NOTE: This method expects a valid Google voice name (e.g., en-US-Neural2-H).
        """
        synthesis_input = texttospeech.SynthesisInput(text=text)

        voice = texttospeech.VoiceSelectionParams(
            name=voice_name,  # Prefer exact name to ensure engine selection
        )

        # Resolve encoding safely
        encoding = getattr(texttospeech.AudioEncoding, audio_encoding, texttospeech.AudioEncoding.MP3)

        audio_config = texttospeech.AudioConfig(
            audio_encoding=encoding,
            speaking_rate=speaking_rate,
            pitch=pitch,
            volume_gain_db=volume_gain_db,
        )

        response = self.client.synthesize_speech(
            input=synthesis_input,
            voice=voice,
            audio_config=audio_config,
        )
        return response.audio_content
