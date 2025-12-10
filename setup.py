"""
Setup script for Arabic Translation Validator package.
"""
from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="arabic-translation-validator",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A comprehensive validation pipeline for English to Arabic translations",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/arabic-translation-validator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Localization",
        "Topic :: Text Processing :: Linguistic",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pandas>=1.3.0",
        "langdetect>=1.0.9",
        "sentence-transformers>=2.2.0",
        "transformers>=4.20.0",
        "torch>=1.9.0",
        "sacrebleu>=2.0.0",
        "bert-score>=0.3.11",
        "tqdm>=4.62.0",
        "python-dotenv>=0.19.0",
        "openpyxl>=3.0.0",
    ],
    entry_points={
        "console_scripts": [
            "arabic-validator=main:main",
        ],
    },
)
