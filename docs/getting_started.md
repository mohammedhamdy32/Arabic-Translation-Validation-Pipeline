# Getting Started

This guide will walk you through setting up the Arabic Translation Validation Pipeline on your local machine.

## Prerequisites

- Python 3.8 or higher
- `pip` and `venv` for package management

## Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/yourusername/arabic-translation-validator.git
    cd arabic-translation-validator
    ```

2.  **Create and activate a virtual environment:**

    Using a virtual environment is highly recommended to avoid conflicts with other projects or system-wide packages.

    ```bash
    # For macOS and Linux
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**

    The required packages are listed in the `requirements.txt` file. Install them using `pip`:

    ```bash
    pip install -r requirements.txt
    ```

    This will download and install all the necessary libraries, including `torch`, `transformers`, and `sentence-transformers`. The initial download may take some time, as it includes pre-trained language models.

## Verifying the Installation

To ensure that the pipeline is installed correctly, you can run the example script provided in the `examples` directory:

```bash
python examples/example_usage.py
```

If the installation was successful, you will see the validation results for the sample data printed to the console. This indicates that the core components of the pipeline are functioning correctly.

Now you are ready to use the validation pipeline on your own data. Proceed to the [Usage](./usage.md) guide for more details.
