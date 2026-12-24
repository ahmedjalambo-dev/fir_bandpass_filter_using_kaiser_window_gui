"""Tests for the filter and the WAV reader. Run them with: python -m unittest"""

import os
import tempfile
import unittest

import numpy as np
from scipy.io import wavfile

from audio_utils import load_wav
from filter_logic import apply_fir_filter, design_kaiser_bandpass_filter

FS = 44100


def tone(frequency, seconds=2, fs=FS):
    t = np.arange(int(seconds * fs)) / fs
    return 0.5 * np.sin(2 * np.pi * frequency * t)


def loudness(audio):
    middle = audio[len(audio) // 4 : -len(audio) // 4]  # skip the edges
    return np.sqrt(np.mean(middle**2))


class FilterTest(unittest.TestCase):
    def setUp(self):
        self.coeffs, _, _ = design_kaiser_bandpass_filter(80, 6000, FS, 40, 100)

    def kept(self, frequency):
        audio = tone(frequency)
        return loudness(apply_fir_filter(audio, self.coeffs)) / loudness(audio)

    def test_keeps_speech_frequencies(self):
        for frequency in (200, 1000, 5000):
            self.assertAlmostEqual(self.kept(frequency), 1, places=2)

    def test_removes_hum_and_hiss(self):
        for frequency in (20, 50, 8000, 15000):
            self.assertLess(self.kept(frequency), 0.001)

    def test_explains_wrong_cutoffs(self):
        with self.assertRaisesRegex(ValueError, "below the upper cutoff"):
            design_kaiser_bandpass_filter(900, 500, FS)
        with self.assertRaisesRegex(ValueError, "4000 Hz"):
            design_kaiser_bandpass_filter(80, 6000, 8000)

    def test_explains_short_audio(self):
        with self.assertRaisesRegex(ValueError, "too short"):
            apply_fir_filter(tone(440, seconds=0.2), self.coeffs)


class LoadWavTest(unittest.TestCase):
    def load(self, samples):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "test.wav")
            wavfile.write(path, FS, samples)
            return load_wav(path)[1]

    def test_every_format_gives_the_same_audio(self):
        audio = tone(440)
        formats = {
            "8-bit": np.round(audio * 127 + 128).astype(np.uint8),
            "16-bit": (audio * 32767).astype(np.int16),
            "32-bit": (audio * 2147483647).astype(np.int32),
            "float": audio.astype(np.float32),
            "stereo": np.stack([(audio * 32767).astype(np.int16)] * 2, axis=1),
        }
        for name, samples in formats.items():
            with self.subTest(name):
                np.testing.assert_allclose(self.load(samples), audio, atol=0.01)


if __name__ == "__main__":
    unittest.main()
