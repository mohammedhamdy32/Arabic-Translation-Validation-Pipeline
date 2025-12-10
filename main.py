#!/usr/bin/env python3
"""
Main application for English to Arabic translation validation.
"""
import argparse
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from config.settings import settings
from core.validation_pipeline import ValidationPipeline
from utils.file_handlers import FileHandler
from utils.logging_config import setup_logging
import pandas as pd

def main():
    """Main application function."""
    parser = argparse.ArgumentParser(
        description='Validate English to Arabic translations',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Validate translations from CSV file
  python main.py data.csv --source-col english --target-col arabic
  
  # Specify output directory and logging
  python main.py data.csv --output-dir ./results --log-file validation.log
  
  # Use Excel file with custom column names
  python main.py data.xlsx --source-col source_text --target-col target_text --id-col row_id
        """
    )
    
    parser.add_argument('input_file', help='Input file with translation pairs (CSV, JSON, Excel)')
    parser.add_argument('--source-col', default='source', help='Name of source text column (default: source)')
    parser.add_argument('--target-col', default='translation', help='Name of target translation column (default: translation)')
    parser.add_argument('--id-col', help='Name of ID column (optional)')
    parser.add_argument('--output-dir', default='./output', help='Output directory for results (default: ./output)')
    parser.add_argument('--log-file', help='Log file path (optional)')
    parser.add_argument('--log-level', default='INFO', choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
                       help='Logging level (default: INFO)')

    args = parser.parse_args()

    # Setup logging
    setup_logging(args.log_file, args.log_level)

    # Create output directory
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        print("🔄 Loading translation data...")
        data = FileHandler.load_data(
            args.input_file,
            args.source_col,
            args.target_col,
            args.id_col
        )

        print(f"✅ Loaded {len(data)} translation pairs")

        # Initialize pipeline
        pipeline = ValidationPipeline(settings)

        # Run validation
        print("🔍 Starting validation...")
        results_df = pipeline.validate_batch(data)

        # Get review list and report
        review_df = pipeline.get_review_list()
        report = pipeline.generate_report()

        # Generate timestamp for filenames
        timestamp = pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")

        # Save full results
        full_results_path = output_dir / f"validation_results_{timestamp}.csv"
        FileHandler.save_results(results_df, full_results_path)

        # Save review list
        if not review_df.empty:
            review_path = output_dir / f"needs_review_{timestamp}.csv"
            FileHandler.save_results(review_df, review_path)
            print(f"📋 Review list saved: {review_path} ({len(review_df)} items)")

        # Save report
        report_path = output_dir / f"validation_report_{timestamp}.json"
        FileHandler.save_report(report, report_path)

        # Print summary
        print("\n" + "="*60)
        print("📊 VALIDATION SUMMARY")
        print("="*60)
        print(f"Total translations: {report['total_translations']}")
        print(f"Needs review: {report['needs_review']} ({report['review_percentage']}%)")
        print(f"Auto-approved: {report['auto_approved']}")
        print(f"Average score: {report['average_score']}")

        print("\n📈 Score Distribution:")
        for category, count in report['score_distribution'].items():
            percentage = (count / report['total_translations']) * 100 if report['total_translations'] > 0 else 0
            print(f"  {category.capitalize()}: {count} ({percentage:.1f}%)")

        print("\n❌ Failure Breakdown:")
        for check_type, count in report['failure_breakdown'].items():
            if count > 0:
                print(f"  {check_type}: {count}")

        print(f"\n💾 Detailed results saved to: {full_results_path}")
        print(f"📄 Report saved to: {report_path}")

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
