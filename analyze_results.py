# S Kishore
# 727823tucy023
# analyze_results.py
"""
Component B: Results Analysis Script
Analyzes and generates reports from tool execution results.
"""

import os
import json
from datetime import datetime
from pathlib import Path


def print_header():
    """Print execution header with roll number and timestamp."""
    print("\n" + "=" * 60)
    print("Results Analysis Script")
    print(f"Roll Number: 727823tucy023")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60 + "\n")


def load_results(filepath):
    """Load results from JSON file."""
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[-] Results file not found: {filepath}")
        return None
    except json.JSONDecodeError:
        print(f"[-] Invalid JSON in: {filepath}")
        return None


def analyze_metadata_results(results):
    """Analyze extracted metadata results."""
    if not results or "items" not in results:
        print("[-] No valid results to analyze")
        return

    items = results.get("items", [])
    
    print(f"\n[+] METADATA ANALYSIS REPORT")
    print(f"[+] Total items analyzed: {len(items)}")
    print(f"[+] Analysis timestamp: {results.get('timestamp', 'N/A')}")
    
    # Calculate statistics
    total_size = 0
    file_count = 0
    dir_count = 0
    errors = 0
    
    print(f"\n[*] Breakdown by type:")
    
    for item in items:
        if "error" in item:
            errors += 1
            print(f"  [-] ERROR: {item.get('error')}")
        else:
            if item.get("is_file"):
                file_count += 1
                total_size += item.get("file_size", 0)
            elif item.get("is_directory"):
                dir_count += 1
    
    print(f"  [✓] Files: {file_count}")
    print(f"  [✓] Directories: {dir_count}")
    print(f"  [✗] Errors: {errors}")
    
    if file_count > 0:
        avg_size = total_size / file_count
        print(f"\n[*] File Statistics:")
        print(f"  Total size: {total_size} bytes ({total_size / 1024:.2f} KB)")
        print(f"  Average size: {avg_size:.2f} bytes")
    
    return {
        "total_items": len(items),
        "files": file_count,
        "directories": dir_count,
        "errors": errors,
        "total_size": total_size,
    }


def analyze_execution_summary(filepath):
    """Analyze execution summary statistics."""
    results = load_results(filepath)
    if not results or not isinstance(results, list):
        return
    
    print(f"\n[+] EXECUTION SUMMARY")
    print(f"[+] Total test cases: {len(results)}")
    
    passed = sum(1 for r in results if r.get("status") == "PASSED")
    failed = sum(1 for r in results if r.get("status") == "FAILED")
    
    print(f"  [✓] Passed: {passed}")
    print(f"  [✗] Failed: {failed}")
    
    total_items = sum(r.get("items_found", 0) for r in results if r.get("status") == "PASSED")
    print(f"  [*] Total items found: {total_items}")
    
    print(f"\n[*] Test case details:")
    for idx, result in enumerate(results, 1):
        status = "PASS" if result.get("status") == "PASSED" else "FAIL"
        print(f"  Test {idx}: {result.get('test_case')} [{status}]")


def generate_report(logs_directory="logs"):
    """Generate comprehensive analysis report."""
    print(f"\n[+] Searching for results in: {logs_directory}")
    
    if not os.path.exists(logs_directory):
        print(f"[-] Logs directory not found: {logs_directory}")
        return
    
    # Find all JSON result files
    result_files = list(Path(logs_directory).glob("test_case_*.json"))
    
    if result_files:
        print(f"\n[+] Found {len(result_files)} test case results")
        for result_file in sorted(result_files):
            print(f"\n[+] Analyzing: {result_file.name}")
            results = load_results(str(result_file))
            if results:
                analyze_metadata_results(results)
    
    # Analyze execution summary
    summary_file = os.path.join(logs_directory, "execution_summary.json")
    if os.path.exists(summary_file):
        analyze_execution_summary(summary_file)
    
    print(f"\n[+] Analysis completed!")


def main():
    print_header()
    generate_report()


if __name__ == "__main__":
    main()
