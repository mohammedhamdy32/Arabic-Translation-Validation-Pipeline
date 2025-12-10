# Arabic Translation Validation Pipeline

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive, modular, and extensible validation pipeline for assessing the quality of English-to-Arabic translations. This tool is designed to automate the quality assurance process by performing a series of checks, from basic linguistic validation to advanced semantic analysis.

## Features

- **Comprehensive Validation:** Performs a wide range of checks, including:
  - Language and script detection
  - Character length and word count ratios
  - Placeholder preservation
  - Semantic similarity using sentence transformers
  - BLEU score calculation (optional)
- **Modular Architecture:** Easily extend the pipeline with new validation checks.
- **Configurable:** Customize validation thresholds, weights, and settings.
- **Multiple Input/Output Formats:** Supports CSV, JSON, and Excel files for both input and output.
- **Detailed Reporting:** Generates detailed reports with overall scores, pass/fail status, and a breakdown of validation results.
- **Command-Line Interface:** Easy-to-use CLI for validating translation files.

## Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/yourusername/arabic-translation-validator.git
    cd arabic-translation-validator
    ```

2.  **Install dependencies:**

    It is recommended to use a virtual environment:

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

## Usage

### Command-Line Interface

The primary way to use the validation pipeline is through the command-line interface. The main script `main.py` accepts an input file and various options to control the validation process.

```bash
python main.py [INPUT_FILE] [OPTIONS]
```

**Example:**

```bash
python main.py examples/sample_data.csv --source-col source --target-col translation --output-dir output
```

This command will:

-   Read the `sample_data.csv` file.
-   Use the `source` and `translation` columns for validation.
-   Save the validation results to the `output` directory.

### As a Library

You can also use the validation pipeline as a library in your own Python projects.

```python
from config.settings import settings
from core.validation_pipeline import ValidationPipeline

# Sample data
sample_data = [
    {
        'id': 1,
        'source': 'Hello world',
        'translation': 'مرحبا بالعالم'
    },
    {
        'id': 2,
        'source': 'This is a test.',
        'translation': 'هذا اختبار.'
    }
]

# Initialize the pipeline
pipeline = ValidationPipeline(settings)

# Validate the data
results_df = pipeline.validate_batch(sample_data)

# Print the results
print(results_df)
```

## Project Structure

```
arabic-translation-validator/
├── config/               # Configuration files
│   ├── __init__.py
│   └── settings.py
├── core/                 # Core validation logic
│   ├── __init__.py
│   ├── arabic_checks.py
│   ├── basic_checks.py
│   ├── semantic_checks.py
│   └── validation_pipeline.py
├── docs/                 # Documentation
├── examples/             # Example usage and data
│   ├── example_usage.py
│   └── sample_data.csv
├── tests/                # Unit tests
├── utils/                # Utility functions
│   ├── __init__.py
│   ├── file_handlers.py
│   └── logging_config.py
├── .gitignore
├── LICENSE
├── main.py               # Main CLI entry point
├── README.md
├── requirements.txt
└── setup.py
```

## Contributing

Contributions are welcome! Please see `CONTRIBUTING.md` for details on how to contribute to this project.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
