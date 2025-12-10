# Configuration

The behavior of the validation pipeline can be customized through the `Settings` class, located in `config/settings.py`. This file contains several dataclasses that control different aspects of the validation process.

## Main Configuration Classes

-   `BasicCheckConfig`: Settings for basic checks like language, script, and length.
-   `SemanticCheckConfig`: Settings for semantic similarity and other NLP-based checks.
-   `ArabicCheckConfig`: Settings for Arabic-specific checks.
-   `PipelineConfig`: General settings for the pipeline, such as batch size and score weights.

## Customizing Settings

You can modify the default settings by creating your own `Settings` object and adjusting the parameters.

### Example

Here is an example of how to create a custom configuration:

```python
from config.settings import Settings

# Create a new settings object
custom_settings = Settings()

# Adjust the minimum semantic similarity score
custom_settings.semantic.min_semantic_similarity = 0.75

# Disable back-translation checks
custom_settings.semantic.back_translation_enabled = False

# Change the weight of the length check
custom_settings.pipeline.weights["length_check"] = 0.05

# Use the custom settings in the pipeline
from core.validation_pipeline import ValidationPipeline
pipeline = ValidationPipeline(custom_settings)
```

## Available Settings

### `BasicCheckConfig`

| Parameter                 | Type    | Default Value                                     | Description                                                                 |
| ------------------------- | ------- | ------------------------------------------------- | --------------------------------------------------------------------------- |
| `target_language`         | `str`   | `"ar"`                                            | The target language code (ISO 639-1).                                       |
| `min_language_confidence` | `float` | `0.8`                                             | The minimum confidence score for the language detection to pass.            |
| `min_length_ratio`        | `float` | `0.3`                                             | The minimum character length ratio (translation / source).                  |
| `max_length_ratio`        | `float` | `3.0`                                             | The maximum character length ratio (translation / source).                  |
| `placeholder_patterns`    | `tuple` | `(r'\{.*?\}', r'\[.*?\]', r'<.*?>')` | Regex patterns to identify placeholders.                                    |
| `arabic_unicode_ranges`   | `tuple` | (various)                                         | Unicode ranges for valid Arabic characters.                                 |

### `SemanticCheckConfig`

| Parameter                   | Type    | Default | Description                                                        |
| --------------------------- | ------- | ------- | ------------------------------------------------------------------ |
| `min_semantic_similarity`   | `float` | `0.6`   | The minimum cosine similarity score for the semantic check to pass. |
| `back_translation_enabled`  | `bool`  | `False` | Whether to enable back-translation checks (requires a model).      |
| `min_bleu_score`            | `float` | `0.3`   | The minimum BLEU score for the back-translation check to pass.     |
| `qe_enabled`                | `bool`  | `False` | Whether to enable Quality Estimation (QE) checks (not implemented). |

### `PipelineConfig`

| Parameter                | Type         | Default                                                                                                                             | Description                                                              |
| ------------------------ | ------------ | ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| `batch_size`             | `int`        | `500`                                                                                                                               | The number of translation pairs to process in a single batch.            |
| `enable_multiprocessing` | `bool`       | `False`                                                                                                                             | Whether to use multiprocessing to speed up validation (not implemented). |
| `max_workers`            | `int`        | `1`                                                                                                                                 | The maximum number of worker processes to use for multiprocessing.       |
| `weights`                | `Dict[str, float]` | `{"language_check": 0.2, "script_check": 0.2, "length_check": 0.1, "placeholder_check": 0.1, "semantic_similarity": 0.4, ...}` | The weights assigned to each validation check for the final score.       |
