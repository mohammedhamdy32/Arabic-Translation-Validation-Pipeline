"""
Configuration settings for the translation validation system.
"""
import os
from dataclasses import dataclass
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

@dataclass
class BasicCheckConfig:
    """Configuration for basic validation checks."""
    target_language: str = "ar"
    min_language_confidence: float = 0.8
    min_length_ratio: float = 0.3
    max_length_ratio: float = 3.0
    placeholder_patterns: tuple = (r'\{.*?\}', r'\[.*?\]', r'<.*?>')
    arabic_unicode_ranges: tuple = (
        (0x0600, 0x06FF), (0x0750, 0x077F), (0x08A0, 0x08FF),
        (0xFB50, 0xFDFF), (0xFE70, 0xFEFF),
    )

@dataclass
class SemanticCheckConfig:
    """Configuration for semantic validation checks."""
    min_semantic_similarity: float = 0.85
    back_translation_enabled: bool = False
    min_bleu_score: float = 0.3
    qe_enabled: bool = False

@dataclass
class ArabicCheckConfig:
    """Configuration for Arabic-specific checks."""
    spell_check_enabled: bool = False

@dataclass
class PipelineConfig:
    """Configuration for the validation pipeline."""
    batch_size: int = 500
    enable_multiprocessing: bool = False
    max_workers: int = 1

    def __post_init__(self):
        self.weights = {
            'language_check': 0.20,
            'script_check': 0.20,
            'length_check': 0.10,
            'placeholder_check': 0.10,
            'semantic_similarity': 0.40,
            'spell_check': 0.0,
            'back_translation': 0.0
        }

class Settings:
    def __init__(self):
        self.basic = BasicCheckConfig()
        self.semantic = SemanticCheckConfig()
        self.arabic = ArabicCheckConfig()
        self.pipeline = PipelineConfig()

settings = Settings()
