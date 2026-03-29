# S Kishore | 727823tucy023 | metadata_extractor | 2026-03-28
"""
Metadata Extractor Tool
Extracts and analyzes metadata from various file types and network data.
"""

import os
import sys
import json
import argparse
from datetime import datetime
from pathlib import Path


class MetadataExtractor:
    """
    Primary metadata extraction and analysis tool for security auditing.
    """

    def __init__(self, verbose=False):
        self.verbose = verbose
        self.roll_number = "727823tucy023"
        self.student_name = "S Kishore"
        self.project_name = "metadata_extractor"
        self.timestamp = datetime.now().isoformat()

    def extract_file_metadata(self, filepath):
        """Extract metadata from files."""
        try:
            path = Path(filepath)
            if not path.exists():
                return {"error": f"File not found: {filepath}"}

            metadata = {
                "filename": path.name,
                "filepath": str(path.absolute()),
                "file_size": path.stat().st_size,
                "created_time": datetime.fromtimestamp(path.stat().st_ctime).isoformat(),
                "modified_time": datetime.fromtimestamp(path.stat().st_mtime).isoformat(),
                "accessed_time": datetime.fromtimestamp(path.stat().st_atime).isoformat(),
                "file_extension": path.suffix,
                "is_file": path.is_file(),
                "is_directory": path.is_dir(),
            }

            if self.verbose:
                print(f"[*] Extracted metadata for: {filepath}")

            return metadata

        except Exception as e:
            return {"error": str(e)}

    def analyze_results(self, metadata_list):
        """Analyze and summarize extracted metadata."""
        analysis = {
            "total_items": len(metadata_list),
            "timestamp": self.timestamp,
            "student": self.student_name,
            "roll_number": self.roll_number,
            "items": metadata_list,
        }
        return analysis

    def run(self, target_path, output_file=None):
        """Main execution function."""
        print(f"\n[+] Metadata Extractor Tool")
        print(f"[+] Student: {self.student_name}")
        print(f"[+] Roll Number: {self.roll_number}")
        print(f"[+] Timestamp: {self.timestamp}\n")

        results = []

        if os.path.isfile(target_path):
            # Single file
            metadata = self.extract_file_metadata(target_path)
            results.append(metadata)
        elif os.path.isdir(target_path):
            # Directory - extract from all files
            for item in os.listdir(target_path):
                item_path = os.path.join(target_path, item)
                metadata = self.extract_file_metadata(item_path)
                results.append(metadata)
        else:
            print(f"[-] Invalid path: {target_path}")
            return

        analysis = self.analyze_results(results)

        # Display results
        print(f"[+] Found {len(results)} items:")
        for item in results:
            if "error" not in item:
                print(f"  - {item['filename']}: {item['file_size']} bytes")

        # Save to JSON if specified
        if output_file:
            try:
                with open(output_file, "w") as f:
                    json.dump(analysis, f, indent=2)
                print(f"\n[+] Results saved to: {output_file}")
            except Exception as e:
                print(f"[-] Error saving results: {e}")

        return analysis


def main():
    parser = argparse.ArgumentParser(
        description="Metadata Extractor Tool for Security Analysis"
    )
    parser.add_argument("target", help="Target file or directory path")
    parser.add_argument(
        "-o", "--output", help="Output JSON file", default="metadata_results.json"
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")

    args = parser.parse_args()

    extractor = MetadataExtractor(verbose=args.verbose)
    extractor.run(args.target, args.output)


if __name__ == "__main__":
    main()
