#!/usr/bin/env python3
"""Generate a faint instrumental background music bed with Gemini Lyria."""

from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_MODEL = "lyria-3.5"
DEFAULT_STYLE = "warm"

STYLE_PROMPTS: dict[str, str] = {
    "warm": (
        "Minimal warm ambient instrumental background music for a short developer demo video. "
        "Soft Rhodes electric piano, gentle subtle felt pad, light brushed pulse at 84 BPM, "
        "calm, clean, unobtrusive."
    ),
    "bright": (
        "Light crisp instrumental background music for a short software demo video. "
        "Soft muted synth plucks, gentle warm bass, steady subtle pulse at 94 BPM, "
        "clean, modern, unobtrusive."
    ),
    "ambient": (
        "Soft atmospheric instrumental background music for a technical walkthrough. "
        "Warm analog pad, gentle slow harmonic swells, no heavy percussion, "
        "calm, clean, unobtrusive."
    ),
}

INSTRUMENTAL_GUARD = "Instrumental only. No vocals, no lyrics, no spoken words, no sudden loud hits."


def build_prompt(prompt: str | None = None, style: str = DEFAULT_STYLE) -> str:
    if prompt and prompt.strip():
        base = prompt.strip()
    elif style in STYLE_PROMPTS:
        base = STYLE_PROMPTS[style]
    else:
        raise ValueError(f"Unknown style {style!r}; expected one of {', '.join(sorted(STYLE_PROMPTS))}")
    lower = base.lower()
    if "no vocals" in lower or "instrumental only" in lower:
        return base
    return f"{base.rstrip('.')} . {INSTRUMENTAL_GUARD}".replace(" . ", ". ")


def decode_audio_data(data: bytes | str) -> bytes:
    return base64.b64decode(data) if isinstance(data, str) else data


def extract_audio_part(response: object) -> tuple[bytes, str]:
    for candidate in getattr(response, "candidates", None) or ():
        content = getattr(candidate, "content", None)
        for part in getattr(content, "parts", None) or ():
            inline = getattr(part, "inline_data", None)
            if inline is None:
                continue
            mime = getattr(inline, "mime_type", "") or ""
            data = getattr(inline, "data", None)
            if data and mime.startswith("audio/"):
                return decode_audio_data(data), mime
    raise RuntimeError("Gemini response did not include an audio inline_data part")


def transcode_to_wav(raw_bytes: bytes, mime_type: str, output: Path, max_seconds: float | None = None) -> float:
    ext = ".mp3" if "mpeg" in mime_type else ".wav"
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
        tmp.write(raw_bytes)
        tmp_path = Path(tmp.name)
    try:
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp_path)]
        if max_seconds is not None and max_seconds > 0:
            cmd.extend(["-t", f"{max_seconds:.3f}"])
        cmd.extend(["-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(output)])
        subprocess.run(cmd, check=True)
    finally:
        tmp_path.unlink(missing_ok=True)
    probe = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(output),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return float(probe.stdout.strip())


def generate_music_bed(
    output: Path,
    *,
    prompt: str | None = None,
    style: str = DEFAULT_STYLE,
    model: str = DEFAULT_MODEL,
    max_seconds: float | None = None,
    usage_output: Path | None = None,
) -> dict[str, object]:
    if not (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")):
        raise RuntimeError("Set GEMINI_API_KEY (or GOOGLE_API_KEY) before generating a music bed")
    from google import genai
    from google.genai import types

    final_prompt = build_prompt(prompt=prompt, style=style)
    client = genai.Client()
    response = client.models.generate_content(
        model=model,
        contents=final_prompt,
        config=types.GenerateContentConfig(response_modalities=["AUDIO"]),
    )
    raw_bytes, mime_type = extract_audio_part(response)
    duration = transcode_to_wav(raw_bytes, mime_type, output, max_seconds=max_seconds)
    report: dict[str, object] = {
        "model": model,
        "style": style if not prompt else "custom",
        "prompt": final_prompt,
        "mime_type": mime_type,
        "output": str(output),
        "duration_seconds": round(duration, 3),
        "sample_rate": 48000,
        "channels": 2,
    }
    if usage_output is not None:
        usage_output.parent.mkdir(parents=True, exist_ok=True)
        usage_output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate a faint instrumental background music bed with Gemini.")
    parser.add_argument("--output", type=Path, required=True, help="Output 48 kHz stereo WAV path")
    parser.add_argument("--prompt", default=None, help="Custom instrumental prompt")
    parser.add_argument("--style", choices=sorted(STYLE_PROMPTS), default=DEFAULT_STYLE, help="Built-in instrumental style")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Gemini music model (default: %(default)s)")
    parser.add_argument("--max-seconds", type=float, default=None, help="Optional max duration trim in seconds")
    parser.add_argument("--usage-output", type=Path, default=None, help="Optional JSON metadata output path")
    args = parser.parse_args(argv)
    report = generate_music_bed(
        args.output,
        prompt=args.prompt,
        style=args.style,
        model=args.model,
        max_seconds=args.max_seconds,
        usage_output=args.usage_output,
    )
    print(f"Wrote {report['output']} ({report['duration_seconds']}s, model={report['model']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
