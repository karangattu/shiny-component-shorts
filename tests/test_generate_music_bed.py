"""Tests for Gemini Lyria instrumental music bed generation."""

from __future__ import annotations

import base64
import importlib.util
import io
import types
import unittest
import wave
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".agents/skills/shiny-component-shorts/scripts/generate_music_bed.py"

spec = importlib.util.spec_from_file_location("generate_music_bed", SCRIPT)
assert spec and spec.loader
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def _tiny_wav_bytes(seconds: float = 0.25, rate: int = 24000) -> bytes:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        wf.writeframes(b"\x00\x00" * int(rate * seconds))
    return buf.getvalue()


class GenerateMusicBedTest(unittest.TestCase):
    def test_build_prompt_appends_instrumental_guard(self) -> None:
        prompt = mod.build_prompt(prompt="Soft piano background")
        self.assertIn("Soft piano background", prompt)
        self.assertIn("No vocals", prompt)

    def test_build_prompt_does_not_duplicate_guard(self) -> None:
        prompt = mod.build_prompt(prompt="Calm synth, no vocals")
        self.assertEqual(prompt, "Calm synth, no vocals")

    def test_build_prompt_rejects_unknown_style(self) -> None:
        with self.assertRaises(ValueError):
            mod.build_prompt(style="metal")

    def test_extract_audio_part_reads_bytes_and_base64(self) -> None:
        raw = b"abc123"
        resp = types.SimpleNamespace(
            candidates=[
                types.SimpleNamespace(
                    content=types.SimpleNamespace(
                        parts=[
                            types.SimpleNamespace(inline_data=None, text="[[A0]]"),
                            types.SimpleNamespace(
                                inline_data=types.SimpleNamespace(
                                    mime_type="audio/mpeg",
                                    data=base64.b64encode(raw).decode("ascii"),
                                )
                            ),
                        ]
                    )
                )
            ]
        )
        data, mime = mod.extract_audio_part(resp)
        self.assertEqual(data, raw)
        self.assertEqual(mime, "audio/mpeg")

    def test_extract_audio_part_errors_when_missing(self) -> None:
        resp = types.SimpleNamespace(candidates=[])
        with self.assertRaises(RuntimeError):
            mod.extract_audio_part(resp)

    def test_transcode_to_wav_produces_48k_stereo(self) -> None:
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "bed.wav"
            dur = mod.transcode_to_wav(_tiny_wav_bytes(0.3), "audio/wav", out)
            self.assertTrue(out.is_file())
            self.assertGreater(dur, 0.2)
            with wave.open(str(out), "rb") as wf:
                self.assertEqual(wf.getframerate(), 48000)
                self.assertEqual(wf.getnchannels(), 2)
                self.assertEqual(wf.getsampwidth(), 2)

    def test_claude_variant_matches_agents_variant(self) -> None:
        claude_script = ROOT / ".claude/skills/shiny-component-shorts/scripts/generate_music_bed.py"
        self.assertEqual(SCRIPT.read_text(encoding="utf-8"), claude_script.read_text(encoding="utf-8"))
