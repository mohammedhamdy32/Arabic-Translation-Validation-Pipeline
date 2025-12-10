# Extending the Pipeline

The validation pipeline is designed to be modular, allowing you to add your own custom validation checks.

## Creating a Custom Validator

To add a new check, you can create a new validator class. It is recommended to follow the structure of the existing validators in the `core` directory.

### Example: A Diacritics Validator

Let's say you want to add a check to ensure that translations have a certain number of Arabic diacritics. You could create a new file `core/diacritics_check.py`:

```python
# core/diacritics_check.py

from typing import Dict, Any

class DiacriticsValidator:
    def __init__(self, min_diacritics: int = 1):
        self.min_diacritics = min_diacritics

    def validate(self, text: str) -> Dict[str, Any]:
        diacritics = ["\u064B", "\u064C", "\u064D", "\u064E", "\u064F", "\u0650", "\u0651", "\u0652"]
        count = sum(text.count(d) for d in diacritics)

        passed = count >= self.min_diacritics

        return {
            "passed": passed,
            "diacritic_count": count
        }
```

## Integrating the New Validator

After creating your validator, you need to integrate it into the main `ValidationPipeline`.

1.  **Import your new validator** in `core/validation_pipeline.py`:

    ```python
    from .diacritics_check import DiacriticsValidator
    ```

2.  **Instantiate it** in the `ValidationPipeline.__init__` method:

    ```python
    def __init__(self, settings):
        # ... existing code ...
        self.diacritics_validator = DiacriticsValidator(min_diacritics=2)
    ```

3.  **Call your validator** in the `validate_single_pair` method and add the result to the `results` dictionary:

    ```python
    def validate_single_pair(self, source: str, translation: str, pair_id: Any = None) -> Dict[str, Any]:
        # ... existing code ...
        diacritics_result = self.diacritics_validator.validate(translation)

        results = {
            # ... existing results ...
            "diacritics_check": diacritics_result
        }
        # ... rest of the method ...
    ```

4.  **Update the scoring** in `_calculate_overall_score` to include your new check:

    ```python
    def _calculate_overall_score(self, results: Dict[str, Any]) -> tuple:
        # ... existing code ...
        scores["diacritics_check"] = 1.0 if results["diacritics_check"]["passed"] else 0.0
        # ... update weights and recalculate score ...
    ```

By following this pattern, you can add any number of custom checks to the pipeline to suit your specific needs.
