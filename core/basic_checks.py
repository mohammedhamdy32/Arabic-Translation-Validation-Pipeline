"""
Basic validation checks for translation quality.
"""
import re
import logging
from langdetect import detect_langs
from typing import Dict, Any

logger = logging.getLogger(__name__)

class BasicValidator:
    """
    Handles basic validation checks for translations.
    """

    def __init__(self, config):
        self.config = config
        self._compile_patterns()

    def _compile_patterns(self):
        """Compile regex patterns for efficiency."""
        self.placeholder_patterns = [
            re.compile(pattern) for pattern in self.config.placeholder_patterns
        ]

        arabic_ranges = []
        for start, end in self.config.arabic_unicode_ranges:
            arabic_ranges.append(f'\\u{start:04x}-\\u{end:04x}')

        arabic_pattern = f"[{''.join(arabic_ranges)}\\s\\d.,!?;:()\\-]+"
        self.arabic_script_pattern = re.compile(f'^{arabic_pattern}$')

    def validate_language(self, text: str) -> Dict[str, Any]:
        """
        Validate that text is in the target language (Arabic).
        """
        try:
            languages = detect_langs(text)
            target_lang_prob = 0.0

            for lang in languages:
                if lang.lang == self.config.target_language:
                    target_lang_prob = lang.prob
                    break

            passed = target_lang_prob >= self.config.min_language_confidence
            return {
                'passed': passed,
                'confidence': target_lang_prob,
                'detected_languages': str(languages)
            }

        except Exception as e:
            logger.warning(f"Language detection failed: {e}")
            return {
                'passed': False,
                'confidence': 0.0,
                'error': str(e)
            }

    def validate_script(self, text: str) -> Dict[str, Any]:
        """
        Validate that text contains only valid Arabic script characters.
        """
        if not text.strip():
            return {'passed': False, 'error': 'Empty text'}

        if self.arabic_script_pattern.match(text):
            return {'passed': True}
        else:
            invalid_chars = []
            for char in text:
                if not self.arabic_script_pattern.match(char) and not char.isspace():
                    invalid_chars.append(f"'{char}' (U+{ord(char):04X})")

            return {
                'passed': False,
                'invalid_characters': invalid_chars[:10]
            }

    def validate_length(self, source: str, translation: str) -> Dict[str, Any]:
        """
        Validate length ratio between source and translation.
        """
        if not source or not translation:
            return {'passed': False, 'error': 'Empty input'}

        char_ratio = len(translation) / len(source) if len(source) > 0 else 0
        word_ratio = len(translation.split()) / len(source.split()) if len(source.split()) > 0 else 0

        passed = (self.config.min_length_ratio <= char_ratio <= self.config.max_length_ratio and
                 self.config.min_length_ratio <= word_ratio <= self.config.max_length_ratio)

        return {
            'passed': passed,
            'char_ratio': round(char_ratio, 3),
            'word_ratio': round(word_ratio, 3),
            'source_length': len(source),
            'translation_length': len(translation)
        }

    def validate_placeholders(self, source: str, translation: str) -> Dict[str, Any]:
        """
        Validate that placeholders are preserved in translation.
        """
        source_placeholders = []
        translation_placeholders = []

        for pattern in self.placeholder_patterns:
            source_placeholders.extend(pattern.findall(source))
            translation_placeholders.extend(pattern.findall(translation))

        missing_placeholders = []
        for placeholder in source_placeholders:
            if placeholder not in translation_placeholders:
                missing_placeholders.append(placeholder)

        passed = len(missing_placeholders) == 0

        return {
            'passed': passed,
            'source_placeholders': source_placeholders,
            'translation_placeholders': translation_placeholders,
            'missing_placeholders': missing_placeholders
        }

    def run_all_checks(self, source: str, translation: str) -> Dict[str, Any]:
        """
        Run all basic validation checks.
        """
        results = {
            'language_check': self.validate_language(translation),
            'script_check': self.validate_script(translation),
            'length_check': self.validate_length(source, translation),
            'placeholder_check': self.validate_placeholders(source, translation)
        }

        basic_passed = all(check['passed'] for check in results.values())
        results['all_passed'] = basic_passed

        return results
