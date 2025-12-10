"""
Main validation pipeline for translation quality assessment.
"""
import logging
import pandas as pd
from typing import Dict, Any, List
from tqdm import tqdm

from .basic_checks import BasicValidator
from .semantic_checks import SemanticValidator
from .arabic_checks import ArabicValidator

logger = logging.getLogger(__name__)

class ValidationPipeline:
    """
    Orchestrates the complete validation process.
    """

    def __init__(self, settings):
        self.config = settings
        self.basic_validator = BasicValidator(settings.basic)
        self.semantic_validator = SemanticValidator(settings.semantic)
        self.arabic_validator = ArabicValidator(settings.arabic)
        self.results = []

    def validate_single_pair(self, source: str, translation: str, pair_id: Any = None) -> Dict[str, Any]:
        """
        Validate a single translation pair.
        """
        try:
            basic_results = self.basic_validator.run_all_checks(source, translation)
            semantic_results = self.semantic_validator.run_all_checks(source, translation)
            arabic_results = self.arabic_validator.run_all_checks(translation)

            results = {
                'pair_id': pair_id,
                'source': source,
                'translation': translation,
                'basic_checks': basic_results,
                'semantic_checks': semantic_results,
                'arabic_checks': arabic_results
            }

            overall_score, weighted_score = self._calculate_overall_score(results)
            results['overall_score'] = overall_score
            results['weighted_score'] = weighted_score
            results['needs_review'] = self._needs_human_review(results)

            return results

        except Exception as e:
            logger.error(f"Validation failed for pair {pair_id}: {e}")
            return {
                'pair_id': pair_id,
                'source': source,
                'translation': translation,
                'error': str(e),
                'needs_review': True
            }

    def _calculate_overall_score(self, results: Dict[str, Any]) -> tuple:
        """
        Calculate overall validation score.
        """
        scores = {}
        weights = self.config.pipeline.weights

        basic = results['basic_checks']
        scores['language_check'] = 1.0 if basic['language_check']['passed'] else 0.0
        scores['script_check'] = 1.0 if basic['script_check']['passed'] else 0.0
        scores['length_check'] = 1.0 if basic['length_check']['passed'] else 0.0
        scores['placeholder_check'] = 1.0 if basic['placeholder_check']['passed'] else 0.0

        semantic = results['semantic_checks']
        if 'similarity_score' in semantic['semantic_similarity']:
            scores['semantic_similarity'] = semantic['semantic_similarity']['similarity_score']
        else:
            scores['semantic_similarity'] = 0.0

        arabic = results['arabic_checks']
        scores['spell_check'] = 1.0 if arabic['spell_check']['passed'] else 0.0
        scores['back_translation'] = 1.0

        weighted_score = sum(scores.get(key, 0) * weight for key, weight in weights.items())

        available_scores = [score for score in scores.values() if score is not None]
        overall_score = sum(available_scores) / len(available_scores) if available_scores else 0.0

        return round(overall_score, 3), round(weighted_score, 3)

    def _needs_human_review(self, results: Dict[str, Any]) -> bool:
        """
        Determine if the translation needs human review.
        """
        basic = results['basic_checks']
        if not basic['script_check']['passed']:
            return True
        if not basic['language_check']['passed']:
            return True
        if not basic['placeholder_check']['passed']:
            return True

        if results['weighted_score'] < 0.7:
            return True

        return False

    def validate_batch(self, data: List[Dict]) -> pd.DataFrame:
        """
        Validate a batch of translation pairs.
        """
        results = []

        for item in tqdm(data, desc="Validating translations"):
            result = self.validate_single_pair(
                item['source'],
                item['translation'],
                item.get('id')
            )
            results.append(result)

        self.results = results
        return self._results_to_dataframe()

    def _results_to_dataframe(self) -> pd.DataFrame:
        """Convert results to a pandas DataFrame."""
        flattened_results = []

        for result in self.results:
            flattened = {
                'pair_id': result.get('pair_id'),
                'source': result.get('source'),
                'translation': result.get('translation'),
                'overall_score': result.get('overall_score', 0),
                'weighted_score': result.get('weighted_score', 0),
                'needs_review': result.get('needs_review', True),
                'error': result.get('error', '')
            }

            basic = result.get('basic_checks', {})
            flattened.update({
                'language_passed': basic.get('language_check', {}).get('passed', False),
                'language_confidence': basic.get('language_check', {}).get('confidence', 0),
                'script_passed': basic.get('script_check', {}).get('passed', False),
                'length_passed': basic.get('length_check', {}).get('passed', False),
                'length_ratio': basic.get('length_check', {}).get('char_ratio', 0),
                'placeholders_passed': basic.get('placeholder_check', {}).get('passed', False)
            })

            semantic = result.get('semantic_checks', {})
            semantic_similarity = semantic.get('semantic_similarity', {})
            flattened.update({
                'semantic_similarity': semantic_similarity.get('similarity_score', 0),
                'semantic_passed': semantic_similarity.get('passed', False)
            })

            flattened_results.append(flattened)

        return pd.DataFrame(flattened_results)

    def get_review_list(self) -> pd.DataFrame:
        """
        Get translations that need human review.
        """
        if not self.results:
            return pd.DataFrame()

        df = self._results_to_dataframe()
        return df[df['needs_review']].sort_values('weighted_score', ascending=True)

    def generate_report(self) -> Dict[str, Any]:
        """
        Generate a summary report of validation results.
        """
        if not self.results:
            return {}

        df = self._results_to_dataframe()
        total_count = len(df)
        review_count = len(df[df['needs_review']])

        report = {
            'total_translations': total_count,
            'needs_review': review_count,
            'auto_approved': total_count - review_count,
            'review_percentage': round((review_count / total_count) * 100, 2) if total_count > 0 else 0,
            'average_score': round(df['weighted_score'].mean(), 3),
            'score_distribution': {
                'excellent': len(df[df['weighted_score'] >= 0.9]),
                'good': len(df[(df['weighted_score'] >= 0.7) & (df['weighted_score'] < 0.9)]),
                'fair': len(df[(df['weighted_score'] >= 0.5) & (df['weighted_score'] < 0.7)]),
                'poor': len(df[df['weighted_score'] < 0.5])
            },
            'failure_breakdown': {
                'language': len(df[~df['language_passed']]),
                'script': len(df[~df['script_passed']]),
                'length': len(df[~df['length_passed']]),
                'placeholders': len(df[~df['placeholders_passed']]),
                'semantic': len(df[~df['semantic_passed']])
            }
        }

        return report
