from unittest import TestCase

from modern_greek_accentuation_eee import accentuation, augmentify, transcription
from modern_greek_accentuation_eee.resources import ULTIMATE


class EmptyAndVowellessInput(TestCase):
    """An empty, blank or vowel-less word comes back instead of raising."""

    def test_accentuation(self):
        self.assertEqual('', accentuation.convert_to_monotonic(''))
        self.assertEqual('', accentuation.put_accent('', ULTIMATE))
        self.assertEqual(' ', accentuation.put_accent_on_the_ultimate(' '))
        self.assertEqual('στ', accentuation.put_accent_on_the_ultimate('στ'))
        self.assertEqual('', accentuation.put_accent_on_syllable(''))

    def test_transcription(self):
        self.assertFalse(transcription.has_rough_breathing(''))
        self.assertEqual('', transcription.erasmian_transcription(''))
        for mark in ('́', '̓'):  # an accent or breathing mark with no letter
            self.assertEqual('', transcription.simple_transcription(mark))
            self.assertEqual('', transcription.modern_transcription(mark))

    def test_deaugmentation(self):
        self.assertEqual('', augmentify.deaugment_past_form('', ''))
        self.assertEqual('θελα', augmentify.deaugment_past_form('ήθελα', ''))
        self.assertEqual('καν', augmentify.deaugment_stem('έκαν', ''))
        self.assertEqual('συν', augmentify.deaugment_prefixed_form('συνε'))
