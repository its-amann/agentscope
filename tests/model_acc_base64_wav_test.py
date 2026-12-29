# -*- coding: utf-8 -*-
"""WAV finalization in the model stream accumulator."""
import base64
from unittest import TestCase

from agentscope._utils._audio import _build_streaming_wav_header
from agentscope.message import Base64Source
from agentscope.model._utils import _AccBase64Source


class AccBase64SourceWavTest(TestCase):
    """``_AccBase64Source.build`` finalizes WAV for any MIME spelling."""

    def test_wav_with_parameters_is_finalized(self) -> None:
        """A parameterized WAV type still gets its real chunk sizes."""
        header = _build_streaming_wav_header(sample_rate=16000)
        pcm = bytes(range(8))
        data = base64.b64encode(header + pcm).decode("ascii")
        for media_type in ("audio/wav", "AUDIO/WAV;rate=16000"):
            with self.subTest(media_type=media_type):
                acc = _AccBase64Source(data=[], media_type=media_type)
                acc.append(Base64Source(data=data, media_type=media_type))
                audio = base64.b64decode(acc.build().data)
                self.assertEqual(
                    int.from_bytes(audio[4:8], "little"),
                    len(audio) - 8,
                )
