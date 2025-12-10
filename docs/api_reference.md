# API Reference

This section provides a detailed reference for the core classes and methods in the validation pipeline.

## `ValidationPipeline`

**`core.validation_pipeline.ValidationPipeline(settings)`**

-   **`validate_single_pair(source, translation, pair_id)`**: Validates a single translation pair.
    -   **Returns**: A dictionary with detailed validation results.
-   **`validate_batch(data)`**: Validates a list of translation pairs.
    -   **Returns**: A pandas DataFrame with the results.
-   **`get_review_list()`**: Returns a DataFrame of pairs that need human review.
-   **`generate_report()`**: Generates a summary report of the validation results.

## `BasicValidator`

**`core.basic_checks.BasicValidator(config)`**

-   **`validate_language(text)`**: Checks if the text is in the target language.
-   **`validate_script(text)`**: Checks if the text uses the correct script.
-   **`validate_length(source, translation)`**: Validates the length ratio.
-   **`validate_placeholders(source, translation)`**: Checks for placeholder preservation.

## `SemanticValidator`

**`core.semantic_checks.SemanticValidator(config)`**

-   **`calculate_semantic_similarity(source, translation)`**: Calculates the cosine similarity between source and translation.
-   **`calculate_bleu_score(source, translation)`**: Calculates the BLEU score.

## `FileHandler`

**`utils.file_handlers.FileHandler`**

-   **`load_data(file_path, source_col, target_col, id_col)`**: Loads data from CSV, JSON, or Excel files.
-   **`save_results(results_df, output_path, format)`**: Saves a DataFrame to a file.
-   **`save_report(report, output_path)`**: Saves a report dictionary to a JSON file.
