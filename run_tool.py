# S Kishore
# 727823tucy023
# run_tool.py
"""
Component B: Tool Execution Script
Runs the metadata extractor on test targets.
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

# Add code directory to path for runtime flexibility
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "code"))

try:
    # Import from code package
    from code.tool_main import MetadataExtractor
except ImportError:
    try:
        # Fallback for runtime environments
        from tool_main import MetadataExtractor
    except ImportError:
        print("[-] Failed to import MetadataExtractor. Check code/tool_main.py")
        sys.exit(1)


def print_header():
    """Print execution header with roll number and timestamp."""
    print("\n" + "=" * 60)
    print("Tool Execution Script")
    print(f"Roll Number: 727823tucy023")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60 + "\n")


def run_test_cases():
    """Execute predefined test cases."""
    extractor = MetadataExtractor(verbose=True)
    
    test_cases = [
        {
            "name": "Test Case 1: Single File Metadata Extraction",
            "description": "Extract metadata from single sample file",
            "target": os.path.join("test_data", "sample_01_basic.txt"),
            "output": os.path.join("logs", "test_case_1_results.json"),
        },
        {
            "name": "Test Case 2: Batch Processing Multiple Files",
            "description": "Extract metadata from entire test_data directory",
            "target": "test_data",
            "output": os.path.join("logs", "test_case_2_results.json"),
        },
        {
            "name": "Test Case 3: Edge Cases and Error Handling",
            "description": "Test with empty files and special cases",
            "target": os.path.join("test_data", "sample_05_empty.txt"),
            "output": os.path.join("logs", "test_case_3_results.json"),
        },
    ]
    
    results_summary = []
    
    for idx, test in enumerate(test_cases, 1):
        print(f"\n[+] TEST {idx}: {test['name']}")
        print(f"[*] Description: {test.get('description', 'N/A')}")
        print(f"[*] Target: {test['target']}")
        
        if not os.path.exists(test['target']):
            print(f"[-] Target not found: {test['target']}")
            continue
        
        try:
            # Run extraction
            analysis = extractor.run(test['target'], test['output'])
            
            # Log result
            results_summary.append({
                "test_case": test['name'],
                "description": test.get('description', 'N/A'),
                "target": test['target'],
                "status": "PASSED",
                "items_found": len(analysis.get('items', [])),
                "timestamp": analysis.get('timestamp'),
            })
            
            print(f"[+] Results saved to: {test['output']}")
            
        except Exception as e:
            print(f"[-] Test case failed: {str(e)}")
            results_summary.append({
                "test_case": test['name'],
                "description": test.get('description', 'N/A'),
                "target": test['target'],
                "status": "FAILED",
                "error": str(e),
            })
    
    # Save summary
    summary_file = os.path.join("logs", "execution_summary.json")
    with open(summary_file, "w") as f:
        json.dump(results_summary, f, indent=2)
    
    print(f"\n[+] Execution summary saved to: {summary_file}")
    print(f"[+] Total test cases: {len(test_cases)}")
    print(f"[+] Passed: {sum(1 for r in results_summary if r.get('status') == 'PASSED')}")
    print(f"[+] Failed: {sum(1 for r in results_summary if r.get('status') == 'FAILED')}")


def main():
    print_header()
    
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)
    
    run_test_cases()
    
    print(f"\n[+] Tool execution completed!")
    print(f"[+] Check logs/ directory for detailed results")


if __name__ == "__main__":
    main()
