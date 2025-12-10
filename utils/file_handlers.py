"""
File handling utilities for reading and writing translation data.
"""
import pandas as pd
import json
import logging
from typing import List, Dict, Any
from pathlib import Path

logger = logging.getLogger(__name__)

class FileHandler:
    """Handles various file formats for translation data."""

    @staticmethod
    def load_data(file_path: str, source_col: str = 'source', target_col: str = 'translation', id_col: str = None) -> List[Dict]:
        """
        Load translation data from various file formats.
        
        Args:
            file_path: Path to the input file
            source_col: Name of the source text column
            target_col: Name of the target translation column
            id_col: Name of the ID column (optional)
            
        Returns:
            List of dictionaries containing translation pairs
        """
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"Data file not found: {file_path}")

        if file_path.suffix.lower() == '.csv':
            return FileHandler._load_csv(file_path, source_col, target_col, id_col)
        elif file_path.suffix.lower() in ['.json', '.jsonl']:
            return FileHandler._load_json(file_path, source_col, target_col, id_col)
        elif file_path.suffix.lower() in ['.xlsx', '.xls']:
            return FileHandler._load_excel(file_path, source_col, target_col, id_col)
        else:
            raise ValueError(f"Unsupported file format: {file_path.suffix}")

    @staticmethod
    def _load_csv(file_path: Path, source_col: str, target_col: str, id_col: str) -> List[Dict]:
        """Load data from CSV file."""
        df = pd.read_csv(file_path)
        return FileHandler._df_to_list(df, source_col, target_col, id_col)

    @staticmethod
    def _load_json(file_path: Path, source_col: str, target_col: str, id_col: str) -> List[Dict]:
        """Load data from JSON or JSONL file."""
        if file_path.suffix.lower() == '.jsonl':
            data = []
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    data.append(json.loads(line))
            df = pd.DataFrame(data)
        else:
            df = pd.read_json(file_path)

        return FileHandler._df_to_list(df, source_col, target_col, id_col)

    @staticmethod
    def _load_excel(file_path: Path, source_col: str, target_col: str, id_col: str) -> List[Dict]:
        """Load data from Excel file."""
        df = pd.read_excel(file_path)
        return FileHandler._df_to_list(df, source_col, target_col, id_col)

    @staticmethod
    def _df_to_list(df: pd.DataFrame, source_col: str, target_col: str, id_col: str) -> List[Dict]:
        """Convert DataFrame to list of dictionaries."""
        if source_col not in df.columns:
            raise ValueError(f"Source column '{source_col}' not found")
        if target_col not in df.columns:
            raise ValueError(f"Target column '{target_col}' not found")

        data = []
        for idx, row in df.iterrows():
            item = {
                'id': row[id_col] if id_col and id_col in df.columns else idx,
                'source': str(row[source_col]),
                'translation': str(row[target_col])
            }
            data.append(item)

        return data

    @staticmethod
    def save_results(results_df: pd.DataFrame, output_path: str, format: str = 'csv'):
        """
        Save validation results to file.
        
        Args:
            results_df: DataFrame containing validation results
            output_path: Path to save the results
            format: Output format ('csv', 'excel', or 'json')
        """
        output_path = Path(output_path)

        if format.lower() == 'csv':
            results_df.to_csv(output_path, index=False, encoding='utf-8-sig')
        elif format.lower() == 'excel':
            results_df.to_excel(output_path, index=False)
        elif format.lower() == 'json':
            results_df.to_json(output_path, orient='records', indent=2, force_ascii=False)
        else:
            raise ValueError(f"Unsupported output format: {format}")

        logger.info(f"Results saved to: {output_path}")

    @staticmethod
    def save_report(report: Dict[str, Any], output_path: str):
        """
        Save validation report to JSON file.
        
        Args:
            report: Dictionary containing validation report
            output_path: Path to save the report
        """
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        logger.info(f"Report saved to: {output_path}")
