#!/usr/bin/env python3
"""
Example usage of the Arabic Translation Validator.
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from config.settings import settings
from core.validation_pipeline import ValidationPipeline
from utils.file_handlers import FileHandler
from utils.logging_config import setup_logging

def example_basic_usage():
    """Basic usage example."""
    print("="*60)
    print("Example 1: Basic Usage")
    print("="*60)
    
    # Setup logging
    setup_logging(log_level='INFO')
    
    # Sample data
    sample_data = [
        {
            'id': 1,
            'source': 'Hello world',
            'translation': 'مرحبا بالعالم'
        },
        {
            'id': 2,
            'source': 'The weather is nice today',
            'translation': 'الطقس جميل اليوم'
        },
        {
            'id': 3,
            'source': 'Please enter your {username}',
            'translation': 'الرجاء إدخال {username} الخاص بك'
        }
    ]
    
    # Initialize pipeline
    pipeline = ValidationPipeline(settings)
    
    # Validate batch
    results_df = pipeline.validate_batch(sample_data)
    
    # Display results
    print("\nValidation Results:")
    print(results_df[['pair_id', 'weighted_score', 'needs_review', 'semantic_similarity']])
    
    # Generate report
    report = pipeline.generate_report()
    print(f"\nSummary:")
    print(f"  Total: {report['total_translations']}")
    print(f"  Needs Review: {report['needs_review']}")
    print(f"  Average Score: {report['average_score']}")

def example_single_validation():
    """Example of validating a single translation pair."""
    print("\n" + "="*60)
    print("Example 2: Single Pair Validation")
    print("="*60)
    
    pipeline = ValidationPipeline(settings)
    
    result = pipeline.validate_single_pair(
        source="Good morning",
        translation="صباح الخير",
        pair_id="test_001"
    )
    
    print(f"\nSource: {result['source']}")
    print(f"Translation: {result['translation']}")
    print(f"Weighted Score: {result['weighted_score']}")
    print(f"Needs Review: {result['needs_review']}")
    
    print("\nBasic Checks:")
    for check_name, check_result in result['basic_checks'].items():
        if isinstance(check_result, dict) and 'passed' in check_result:
            print(f"  {check_name}: {'✅' if check_result['passed'] else '❌'}")

def example_custom_settings():
    """Example with custom settings."""
    print("\n" + "="*60)
    print("Example 3: Custom Settings")
    print("="*60)
    
    from config.settings import Settings
    
    # Create custom settings
    custom_settings = Settings()
    custom_settings.basic.min_language_confidence = 0.9  # Stricter language check
    custom_settings.semantic.min_semantic_similarity = 0.7  # Higher similarity threshold
    custom_settings.pipeline.weights['semantic_similarity'] = 0.5  # More weight on semantics
    
    pipeline = ValidationPipeline(custom_settings)
    
    result = pipeline.validate_single_pair(
        source="Thank you very much",
        translation="شكرا جزيلا",
        pair_id="custom_001"
    )
    
    print(f"\nWeighted Score: {result['weighted_score']}")
    print(f"Semantic Similarity: {result['semantic_checks']['semantic_similarity']['similarity_score']}")

if __name__ == "__main__":
    example_basic_usage()
    example_single_validation()
    example_custom_settings()
    
    print("\n" + "="*60)
    print("✅ Examples completed!")
    print("="*60)
