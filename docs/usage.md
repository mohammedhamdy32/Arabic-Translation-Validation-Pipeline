# Usage Guide

The Arabic Translation Validation Pipeline can be used both as a command-line tool and as a Python library. This guide provides detailed instructions for both use cases.

## Command-Line Interface (CLI)

The CLI is the most straightforward way to validate a file of translation pairs. The `main.py` script is the entry point for the CLI.

### Basic Command

```bash
python main.py <input_file> [options]
```

-   `<input_file>`: The path to your input file (CSV, JSON, or Excel).

### Options

-   `--source-col <name>`: The name of the column containing the source (English) text. Defaults to `source`.
-   `--target-col <name>`: The name of the column containing the target (Arabic) text. Defaults to `translation`.
-   `--id-col <name>`: The name of the column containing a unique identifier for each pair (optional).
-   `--output-dir <path>`: The directory where the results will be saved. Defaults to `./output`.
-   `--log-file <path>`: The path to a file where logs will be saved (optional).
-   `--log-level <level>`: The logging level (`DEBUG`, `INFO`, `WARNING`, `ERROR`). Defaults to `INFO`.

### Examples

-   **Validate a CSV file with default column names:**

    ```bash
    python main.py data/my_translations.csv
    ```

-   **Validate an Excel file with custom column names:**

    ```bash
    python main.py data/translations.xlsx --source-col English --target-col Arabic
    ```

-   **Save results to a specific directory and enable debug logging:**

    ```bash
    python main.py data/data.json --output-dir results/ --log-level DEBUG
    ```

## Python Library

You can integrate the validation pipeline into your own Python applications.

### Validating a List of Dictionaries

```python
from config.settings import settings
from core.validation_pipeline import ValidationPipeline

# Your data
data = [
    {"id": 1, "source": "Hello", "translation": "مرحبا"},
    {"id": 2, "source": "Goodbye", "translation": "وداعا"}
]

# Initialize the pipeline
pipeline = ValidationPipeline(settings)

# Validate the data
results_df = pipeline.validate_batch(data)

# The results are returned as a pandas DataFrame
print(results_df)
```

### Validating a Single Pair

```python
from config.settings import settings
from core.validation_pipeline import ValidationPipeline

pipeline = ValidationPipeline(settings)

result = pipeline.validate_single_pair(
    source="This is a test.",
    translation="هذا اختبار."
)

import json
print(json.dumps(result, indent=2, ensure_ascii=False))
```

This will produce a detailed JSON object with the results of all validation checks for the single pair.
