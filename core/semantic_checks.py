"""
Semantic validation checks for translation quality.
"""
import logging
from typing import Dict, Any

try:
    from sentence_transformers import SentenceTransformer, util
    from bert_score import score as bert_score
    import sacrebleu
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SENTENCE_TRANSFORMERS_AVAILABLE = False

logger = logging.getLogger(__name__)

class SemanticValidator:
    """
    Handles semantic validation checks for translations.
    """

    def __init__(self, config):
        self.config = config
        self.model = None
        self._load_models()

    def _load_models(self):
        """Load required ML models for semantic validation."""
        if SENTENCE_TRANSFORMERS_AVAILABLE:
            try:
                self.model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
                logger.info("Loaded multilingual sentence transformer model")
            except Exception as e:
                logger.error(f"Failed to load model: {e}")
                self.model = None
        else:
            logger.warning("Sentence transformers not available.")

    def calculate_semantic_similarity(self, source: str, translation: str) -> Dict[str, Any]:
        """
        Calculate semantic similarity between source and translation.
        """
        if self.model is None:
            return {
                'passed': False,
                'error': 'Model not available',
                'similarity_score': 0.0
            }

        try:
            source_embedding = self.model.encode(source, convert_to_tensor=True)
            translation_embedding = self.model.encode(translation, convert_to_tensor=True)

            similarity = util.cos_sim(source_embedding, translation_embedding).item()

            passed = similarity >= self.config.min_semantic_similarity

            return {
                'passed': passed,
                'similarity_score': round(similarity, 4)
            }

        except Exception as e:
            logger.error(f"Semantic similarity calculation failed: {e}")
            return {
                'passed': False,
                'error': str(e),
                'similarity_score': 0.0
            }

    def calculate_bleu_score(self, source: str, translation: str) -> Dict[str, Any]:
        """
        Calculate BLEU score (if back-translation is enabled).
        """
        if not self.config.back_translation_enabled:
            return {'passed': True, 'score': None}

        try:
            bleu = sacrebleu.sentence_bleu(translation, [source])
            passed = bleu.score >= self.config.min_bleu_score * 100

            return {
                'passed': passed,
                'score': round(bleu.score, 2)
            }

        except Exception as e:
            logger.error(f"BLEU score calculation failed: {e}")
            return {
                'passed': False,
                'error': str(e),
                'score': 0.0
            }

    def run_all_checks(self, source: str, translation: str) -> Dict[str, Any]:
        """
        Run all semantic validation checks.
        """
        results = {
            'semantic_similarity': self.calculate_semantic_similarity(source, translation),
            'bleu_score': self.calculate_bleu_score(source, translation)
        }

        semantic_passed = all(check['passed'] for check in results.values())
        results['all_passed'] = semantic_passed

        return results
