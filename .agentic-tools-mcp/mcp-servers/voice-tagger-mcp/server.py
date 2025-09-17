#!/usr/bin/env python3
"""
Voice Tagger MCP Server

Analyzes voice demo audio files (wav/mp3) and tags them with attributes
useful for end-users selecting a TTS voice: style, tone, pacing, brightness,
expressiveness, gender estimate, best use-cases, and more.

Usage (as an MCP server, stdio):
  python server.py

Tools exposed:
- tag_voice_file: Analyze one or more audio files and produce tags
- batch_tag_directory: Recursively analyze audio files in a directory
- list_attributes_schema: Describe the tagging schema and value meanings
- health_check: Simple readiness probe
"""
from __future__ import annotations

import json
import math
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# --- MCP imports (guarded) ---
try:
    from mcp.server import Server
    from mcp.types import Tool, TextContent
    import mcp.server.stdio
except Exception as e:
    print(
        "Error: MCP library not installed. Run: pip install mcp",
        file=sys.stderr,
    )
    raise

# --- Audio analysis imports (guarded) ---
# We use librosa for broad codec support (via audioread) and rich feature extraction
try:
    import numpy as np
    import librosa
    import librosa.display  # noqa: F401 (ensures backends available)
except Exception as e:
    print(
        "Error: audio analysis dependencies not installed.\n"
        "Install with: pip install mcp librosa soundfile numpy scipy",
        file=sys.stderr,
    )
    raise


# Initialize the MCP server
server = Server("voice-tagger-mcp")


# -----------------------------
# Feature extraction utilities
# -----------------------------
@dataclass
class AudioFeatures:
    duration_sec: float
    sample_rate: int
    tempo_bpm: Optional[float]
    onset_rate_per_sec: Optional[float]
    spectral_centroid_norm: float  # 0..1 vs Nyquist
    zcr_mean: float
    rms_mean: float
    rms_std: float
    f0_median: Optional[float]
    f0_std: Optional[float]
    hi_energy_ratio: float         # energy above ~6kHz
    band_3k_8k_ratio: float        # presence/brightness band


def safe_float(v: Any) -> Optional[float]:
    try:
        if v is None:
            return None
        f = float(v)
        if math.isnan(f) or math.isinf(f):
            return None
        return f
    except Exception:
        return None


def load_audio(path: Path, target_sr: int = 22050, max_duration_sec: Optional[float] = 60.0) -> Tuple[np.ndarray, int]:
    """Load mono audio. Optionally trim to max_duration_sec for speed and consistency."""
    # librosa.load supports mp3/wav via audioread
    y, sr = librosa.load(str(path), sr=target_sr, mono=True, duration=max_duration_sec)
    if y.size == 0:
        raise ValueError("Empty or unreadable audio")
    # Normalize to prevent scale issues
    peak = np.max(np.abs(y))
    if peak > 0:
        y = y / peak
    return y, sr


def band_energy_ratios(y: np.ndarray, sr: int) -> Tuple[float, float]:
    """Compute energy ratios in two bands:
    - hi_energy_ratio: >6kHz (sibilance/air)
    - band_3k_8k_ratio: 3–8kHz (presence/brightness)
    Returned as fractions of total energy (0..1).
    """
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512)) ** 2  # power spectrogram
    freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
    total = np.sum(S) + 1e-12

    hi_mask = (freqs >= 6000)
    band_3k_8k_mask = (freqs >= 3000) & (freqs <= 8000)

    hi_energy = np.sum(S[hi_mask, :])
    band_3k_8k_energy = np.sum(S[band_3k_8k_mask, :])

    return float(hi_energy / total), float(band_3k_8k_energy / total)


def extract_features(y: np.ndarray, sr: int) -> AudioFeatures:
    duration = float(librosa.get_duration(y=y, sr=sr))

    # Tempo and onsets
    tempo_bpm = None
    onset_rate = None
    try:
        tempo_bpm, _ = librosa.beat.beat_track(y=y, sr=sr)
        onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")
        onset_rate = float(len(onsets) / max(duration, 1e-6))
    except Exception:
        pass

    # Spectral centroid (brightness proxy, normalized by Nyquist)
    try:
        centroid = librosa.feature.spectral_centroid(y=y, sr=sr)
        centroid_mean = float(np.mean(centroid))
        spectral_centroid_norm = centroid_mean / (sr / 2.0)
        spectral_centroid_norm = float(np.clip(spectral_centroid_norm, 0.0, 1.0))
    except Exception:
        spectral_centroid_norm = 0.5

    # Zero crossing rate
    try:
        zcr = librosa.feature.zero_crossing_rate(y)
        zcr_mean = float(np.mean(zcr))
    except Exception:
        zcr_mean = 0.0

    # Loudness/dynamics
    try:
        rms = librosa.feature.rms(y=y)
        rms_mean = float(np.mean(rms))
        rms_std = float(np.std(rms))
    except Exception:
        rms_mean, rms_std = 0.0, 0.0

    # Fundamental frequency (pitch)
    f0_median = None
    f0_std = None
    try:
        # Use pYIN if available in librosa; returns Hz with NaNs where unvoiced
        f0, _, _ = librosa.pyin(y, fmin=librosa.note_to_hz('C2'), fmax=librosa.note_to_hz('C7'), sr=sr)
        valid = f0[~np.isnan(f0)]
        if valid.size > 0:
            f0_median = float(np.median(valid))
            f0_std = float(np.std(valid))
    except Exception:
        pass

    hi_ratio, band_ratio = band_energy_ratios(y, sr)

    return AudioFeatures(
        duration_sec=duration,
        sample_rate=sr,
        tempo_bpm=safe_float(tempo_bpm),
        onset_rate_per_sec=safe_float(onset_rate),
        spectral_centroid_norm=float(spectral_centroid_norm),
        zcr_mean=float(zcr_mean),
        rms_mean=float(rms_mean),
        rms_std=float(rms_std),
        f0_median=safe_float(f0_median),
        f0_std=safe_float(f0_std),
        hi_energy_ratio=float(hi_ratio),
        band_3k_8k_ratio=float(band_ratio),
    )


# -----------------------------
# Heuristic tagging
# -----------------------------
@dataclass
class VoiceTags:
    style: str
    tone: str
    pacing: str
    brightness: str
    expressiveness: str
    dynamics: str
    sibilance: str
    gender_estimate: str
    pitch_class: str
    best_use_cases: List[str]
    confidence: float


def classify_levels(value: float, low: float, high: float) -> str:
    if value <= low:
        return "low"
    if value >= high:
        return "high"
    return "medium"


def estimate_gender_and_pitch_class(f0_median: Optional[float]) -> Tuple[str, str]:
    if f0_median is None:
        return "neutral", "unknown"
    # Rough speech pitch ranges (Hz), not strict: male ~85–180, female ~165–255
    if f0_median < 150:
        return "male", "low"
    if f0_median > 200:
        return "female", "high"
    return "neutral", "mid"


def map_tone(bright_level: str, pace_level: str, dynamics_level: str) -> str:
    if bright_level == "high":
        return "bright"
    if bright_level == "low" and pace_level != "fast":
        return "warm"
    # Subtle preference: high dynamics + medium brightness → conversational
    if dynamics_level == "high":
        return "conversational"
    return "neutral"


def map_style(bright_level: str, pace_level: str, express_level: str, dynamics_level: str) -> str:
    # Character if very expressive and dynamic
    if express_level == "high" and dynamics_level == "high":
        return "character"
    # Commercial if bright, fast, dynamic
    if bright_level == "high" and pace_level == "fast" and dynamics_level != "low":
        return "commercial"
    # Documentary if neutral/serious profile
    if bright_level == "medium" and pace_level in ("slow", "moderate"):
        return "documentary"
    # E-learning/Audiobook for warm or slower, steady delivery
    if bright_level == "low" and pace_level in ("slow", "moderate"):
        return "audiobook"
    # Default to narration/e-learning
    return "narration"


def pick_use_cases(style: str, tone: str, gender: str, bright_level: str, express_level: str) -> List[str]:
    cases: List[str] = []
    if style in ("narration", "audiobook"):
        cases += ["audiobook narration", "e-learning", "documentary"]
    if style == "commercial":
        cases += ["commercial spots", "promo", "product explainers"]
    if style == "character":
        cases += ["game characters", "animation", "drama dialogue"]
    if tone == "warm":
        cases += ["meditation", "storytelling"]
    if tone == "bright":
        cases += ["tech explainers", "upbeat promos"]
    if express_level == "high":
        cases += ["trailer voice", "dynamic reads"]
    # De-duplicate
    seen = set()
    uniq = []
    for c in cases:
        if c not in seen:
            uniq.append(c)
            seen.add(c)
    return uniq[:6]


def estimate_pacing(onset_rate_per_sec: Optional[float]) -> str:
    if onset_rate_per_sec is None:
        return "moderate"
    if onset_rate_per_sec < 1.0:
        return "slow"
    if onset_rate_per_sec > 2.0:
        return "fast"
    return "moderate"


def tag_from_features(f: AudioFeatures) -> VoiceTags:
    # Brightness from spectral centroid
    bright_level = classify_levels(f.spectral_centroid_norm, low=0.33, high=0.6)

    # Expressiveness: combination of pitch variance and loudness variance
    pitch_var = 0.0 if f.f0_std is None else f.f0_std
    expr_score = (pitch_var / 30.0) + (f.rms_std / max(f.rms_mean + 1e-6, 1e-6))
    expr_level = classify_levels(expr_score, low=0.3, high=0.8)

    # Dynamics: RMS std alone
    dyn_level = classify_levels(f.rms_std, low=0.02, high=0.06)

    # Sibilance from hi-energy ratio
    sibil_level = classify_levels(f.hi_energy_ratio, low=0.02, high=0.06)

    # Pacing from onset rate
    pace = estimate_pacing(f.onset_rate_per_sec)

    # Gender & pitch class
    gender, pitch_class = estimate_gender_and_pitch_class(f.f0_median)

    # Tone and style
    tone = map_tone(bright_level, pace, dyn_level)
    style = map_style(bright_level, pace, expr_level, dyn_level)

    use_cases = pick_use_cases(style, tone, gender, bright_level, expr_level)

    # Confidence: basic aggregation of available features
    components = [
        1.0 - abs(0.5 - f.spectral_centroid_norm) * 2.0,
        1.0 if f.f0_median is not None else 0.7,
        1.0 if f.onset_rate_per_sec is not None else 0.8,
    ]
    confidence = float(np.clip(np.mean(components), 0.5, 0.98))

    return VoiceTags(
        style=style,
        tone=tone,
        pacing=pace,
        brightness=bright_level,
        expressiveness=expr_level,
        dynamics=dyn_level,
        sibilance=sibil_level,
        gender_estimate=gender,
        pitch_class=pitch_class,
        best_use_cases=use_cases,
        confidence=confidence,
    )


# -----------------------------
# Public API (MCP tools)
# -----------------------------

def analyze_path(path: Path, max_duration_sec: Optional[float] = 60.0) -> Dict[str, Any]:
    y, sr = load_audio(path, target_sr=22050, max_duration_sec=max_duration_sec)
    feats = extract_features(y, sr)
    tags = tag_from_features(feats)

    result: Dict[str, Any] = {
        "file": str(path),
        "duration_seconds": round(feats.duration_sec, 2),
        "sample_rate": feats.sample_rate,
        "features": {
            "tempo_bpm": safe_float(feats.tempo_bpm),
            "onset_rate_per_sec": safe_float(feats.onset_rate_per_sec),
            "spectral_centroid_norm": round(float(feats.spectral_centroid_norm), 4),
            "zcr_mean": round(float(feats.zcr_mean), 4),
            "rms_mean": round(float(feats.rms_mean), 4),
            "rms_std": round(float(feats.rms_std), 4),
            "f0_median_hz": safe_float(feats.f0_median),
            "f0_std": safe_float(feats.f0_std),
            "hi_energy_ratio": round(float(feats.hi_energy_ratio), 4),
            "band_3k_8k_ratio": round(float(feats.band_3k_8k_ratio), 4),
        },
        "tags": {
            "style": tags.style,
            "tone": tags.tone,
            "pacing": tags.pacing,
            "brightness": tags.brightness,
            "expressiveness": tags.expressiveness,
            "dynamics": tags.dynamics,
            "sibilance": tags.sibilance,
            "gender_estimate": tags.gender_estimate,
            "pitch_class": tags.pitch_class,
            "best_use_cases": tags.best_use_cases,
            "confidence": round(tags.confidence, 3),
        },
    }
    return result


@server.call_tool()
async def tag_voice_file(arguments: dict) -> List[TextContent]:
    """Analyze one or more audio files and return tagging metadata.

    Args:
      - path: string path to a single file
      - paths: array of file paths
      - maxDurationSec: optional float, max seconds to analyze per file (default 60)
    """
    paths: List[str] = []
    if isinstance(arguments.get("path"), str):
        paths.append(arguments["path"]) 
    if isinstance(arguments.get("paths"), list):
        paths.extend([p for p in arguments["paths"] if isinstance(p, str)])

    max_duration = arguments.get("maxDurationSec", 60.0)

    if not paths:
        return [TextContent(type="text", text="Error: Provide 'path' or 'paths' of audio files")]

    results: List[Dict[str, Any]] = []
    errors: List[Dict[str, str]] = []

    for p in paths:
        try:
            res = analyze_path(Path(p), max_duration_sec=max_duration)
            results.append(res)
        except Exception as e:
            errors.append({"file": p, "error": str(e)})

    payload = {"results": results, "errors": errors}
    return [TextContent(type="text", text=json.dumps(payload, indent=2))]


@server.call_tool()
async def batch_tag_directory(arguments: dict) -> List[TextContent]:
    """Recursively scan a directory for audio files and analyze them.

    Args:
      - dir: directory path (string)
      - patterns: array of extensions to include (default [".wav", ".mp3", ".m4a", ".flac"]) 
      - limit: max number of files (default 50)
      - maxDurationSec: per-file analysis cap (default 60)
    """
    directory = arguments.get("dir")
    if not isinstance(directory, str) or not directory:
        return [TextContent(type="text", text="Error: 'dir' (string) is required")]

    patterns = arguments.get("patterns") or [".wav", ".mp3", ".m4a", ".flac"]
    if not isinstance(patterns, list) or not all(isinstance(x, str) for x in patterns):
        return [TextContent(type="text", text="Error: 'patterns' must be an array of strings")]

    limit = arguments.get("limit", 50)
    max_duration = arguments.get("maxDurationSec", 60.0)

    root = Path(directory)
    if not root.exists() or not root.is_dir():
        return [TextContent(type="text", text=f"Error: directory not found: {directory}")]

    found: List[str] = []
    for ext in patterns:
        found.extend([str(p) for p in root.rglob(f"*{ext}")])
    found = sorted(found)[: int(limit)]

    results: List[Dict[str, Any]] = []
    errors: List[Dict[str, str]] = []

    for fpath in found:
        try:
            res = analyze_path(Path(fpath), max_duration_sec=max_duration)
            results.append(res)
        except Exception as e:
            errors.append({"file": fpath, "error": str(e)})

    payload = {"scanned": len(found), "results": results, "errors": errors}
    return [TextContent(type="text", text=json.dumps(payload, indent=2))]


@server.call_tool()
async def list_attributes_schema(arguments: dict) -> List[TextContent]:
    """Describe the attributes produced by this server and their meanings."""
    schema = {
        "attributes": {
            "style": "High-level voice application style (narration, audiobook, commercial, character, documentary)",
            "tone": "Warm/Bright/Neutral/Conversational – perceptual color of the voice",
            "pacing": "slow/moderate/fast – estimated from onset rate",
            "brightness": "low/medium/high – spectral centroid vs Nyquist",
            "expressiveness": "low/medium/high – variation in pitch & loudness",
            "dynamics": "low/medium/high – loudness variability",
            "sibilance": "low/medium/high – high-frequency energy ratio",
            "gender_estimate": "male/female/neutral – rough estimate from median pitch (Hz)",
            "pitch_class": "low/mid/high/unknown – relative pitch range",
            "best_use_cases": "List of suggested applications",
            "confidence": "0–1 confidence in tagging stability",
        },
        "feature_notes": {
            "tempo_bpm": "Estimated tempo; not always meaningful for speech",
            "onset_rate_per_sec": "Event rate; proxy for pacing",
            "spectral_centroid_norm": "0..1 brightness indicator",
            "zcr_mean": "Zero-crossing rate; noisiness/brightness proxy",
            "rms_mean": "Average loudness (normalized units)",
            "rms_std": "Loudness variability",
            "f0_median_hz": "Median fundamental frequency (Hz)",
            "f0_std": "Pitch variability",
            "hi_energy_ratio": ">6kHz energy fraction (sibilance/air)",
            "band_3k_8k_ratio": "3–8kHz presence/brightness band energy fraction",
        },
    }
    return [TextContent(type="text", text=json.dumps(schema, indent=2))]


@server.call_tool()
async def health_check(arguments: dict) -> List[TextContent]:
    return [TextContent(type="text", text=json.dumps({"status": "ok"}))]


# Register available tools (OpenAPI-style schemas)
server.list_tools = lambda: [
    Tool(
        name="tag_voice_file",
        description=(
            "Analyze one or more audio files and return tags: style, tone, pacing, "
            "brightness, expressiveness, dynamics, sibilance, gender estimate, pitch class, best use cases."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Path to a single audio file"},
                "paths": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Array of audio file paths",
                },
                "maxDurationSec": {
                    "type": "number",
                    "description": "Per-file analysis cap in seconds (default 60)",
                },
            },
            "anyOf": [
                {"required": ["path"]},
                {"required": ["paths"]},
            ],
        },
    ),
    Tool(
        name="batch_tag_directory",
        description="Recursively scan a directory for audio files and tag them",
        inputSchema={
            "type": "object",
            "properties": {
                "dir": {"type": "string", "description": "Directory to scan"},
                "patterns": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Filename extensions to include (e.g., .wav, .mp3)",
                },
                "limit": {"type": "integer", "description": "Max files to process (default 50)"},
                "maxDurationSec": {"type": "number", "description": "Per-file analysis cap (default 60)"},
            },
            "required": ["dir"],
        },
    ),
    Tool(
        name="list_attributes_schema",
        description="Describe the output tagging attributes and supporting features",
        inputSchema={"type": "object", "properties": {}},
    ),
    Tool(
        name="health_check",
        description="Simple readiness probe",
        inputSchema={"type": "object", "properties": {}},
    ),
]


async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options(),
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
