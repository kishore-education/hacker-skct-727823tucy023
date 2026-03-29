# S Kishore | 727823tucy023 | TEST DATA GUIDE | 2026-03-29
"""
Test Data Guide for Metadata Extractor Tool

This document explains all the sample test files and how to use them.
"""

## Test Data Overview

The `test_data/` directory contains 10 sample files representing different file types and sizes.
Each file is designed to test specific aspects of the metadata extractor.

## Test Data Inventory

### 1. sample_01_basic.txt (Plain Text) - ~500 bytes
- **Purpose**: Basic text file metadata extraction
- **Test Case**: TC1 (Single File)
- **Contents**: Project information and metadata field descriptions
- **Metadata Expected**: Standard file metadata with .txt extension

### 2. sample_02_config.json (JSON) - ~400 bytes
- **Purpose**: JSON file metadata extraction
- **Test Case**: TC2 (Batch)
- **Contents**: JSON configuration with project settings
- **Metadata Expected**: JSON extension, smaller size

### 3. sample_03_script.py (Python) - ~300 bytes
- **Purpose**: Python source code metadata extraction
- **Test Case**: TC2 (Batch)
- **Contents**: Sample Python script with function definition
- **Metadata Expected**: .py extension, code file size

### 4. sample_04_readme.md (Markdown) - ~250 bytes
- **Purpose**: Markdown documentation metadata extraction
- **Test Case**: TC2 (Batch)
- **Contents**: Test case documentation
- **Metadata Expected**: .md extension, documentation format

### 5. sample_05_empty.txt (Empty File) - 0 bytes
- **Purpose**: Edge case - empty file handling
- **Test Case**: TC3 (Edge Cases)
- **Contents**: Empty (no content)
- **Metadata Expected**: 0 file size, valid metadata despite empty content

### 6. sample_06_data.csv (CSV) - ~350 bytes
- **Purpose**: CSV data file metadata extraction
- **Test Case**: TC2 (Batch)
- **Contents**: Tabular data with student information
- **Metadata Expected**: .csv extension, data file

### 7. sample_07_config.ini (INI) - ~350 bytes
- **Purpose**: INI configuration file metadata extraction
- **Test Case**: TC2 (Batch)
- **Contents**: Configuration settings in INI format
- **Metadata Expected**: .ini extension, config file

### 8. sample_08_content.txt (Multi-line Text) - ~400 bytes
- **Purpose**: Multi-line text file metadata extraction
- **Test Case**: TC2 (Batch)
- **Contents**: 10 lines of descriptive text
- **Metadata Expected**: .txt extension, larger text file

### 9. sample_09_manifest.xml (XML) - ~600 bytes
- **Purpose**: XML file metadata extraction
- **Test Case**: TC2 (Batch)
- **Contents**: XML manifest with test case definitions
- **Metadata Expected**: .xml extension, structured data

### 10. sample_10_script.sh (Shell Script) - ~300 bytes
- **Purpose**: Shell script metadata extraction
- **Test Case**: TC2 (Batch)
- **Contents**: Bash script with metadata comments
- **Metadata Expected**: .sh extension, executable script

## Test Case Breakdown

### Test Case 1: Single File Metadata Extraction
Target: `test_data/sample_01_basic.txt`
- Extracts metadata from a single plain text file
- Tests basic file information retrieval
- Expected Output: 
  {
    "total_items": 1,
    "items": [
      {
        "filename": "sample_01_basic.txt",
        "file_size": ~500,
        "file_extension": ".txt",
        "is_file": true,
        "created_time": "ISO8601 timestamp",
        "modified_time": "ISO8601 timestamp"
      }
    ]
  }

### Test Case 2: Batch Processing Multiple Files
Target: `test_data/` (entire directory)
- Extracts metadata from all 10 test data files
- Demonstrates batch processing capability
- Tests diverse file types in single operation
- Expected Output:
  {
    "total_items": 10,
    "items": [
      {"filename": "sample_01_basic.txt", "file_size": ~500},
      {"filename": "sample_02_config.json", "file_size": ~400},
      {"filename": "sample_03_script.py", "file_size": ~300},
      ... (7 more files)
    ]
  }

### Test Case 3: Edge Cases and Error Handling
Target: `test_data/sample_05_empty.txt`
- Tests handling of edge cases (empty file)
- Verifies graceful error handling
- Demonstrates robustness with unusual file sizes
- Expected Output:
  {
    "total_items": 1,
    "items": [
      {
        "filename": "sample_05_empty.txt",
        "file_size": 0,
        "file_extension": ".txt",
        "is_file": true
      }
    ]
  }

## File Type Coverage

The test data covers:
- Plain text files (.txt) - 3 files
- Code files (.py, .sh) - 2 files
- Data files (.csv, .json) - 2 files
- Configuration files (.ini, .xml) - 2 files
- Documentation (.md) - 1 file
- Empty files - 1 file

Total: 10 files with 3+ different testing scenarios

## How to Use Test Data

### Running Individual Test Cases

```bash
# Test Case 1: Single File
python code/tool_main.py test_data/sample_01_basic.txt

# Test Case 2: Batch Directory
python code/tool_main.py test_data

# Test Case 3: Edge Case
python code/tool_main.py test_data/sample_05_empty.txt
```

### Running Full Pipeline with Test Data

```bash
# This automatically uses test_data/ directory
python run_tool.py

# Outputs saved to logs/test_case_*.json
```

### Analyzing Test Results

```bash
python analyze_results.py

# Generates comprehensive statistics on all test cases
```

## Expected Results Characteristics

### Test Case 1 Results
- Single file extraction
- ~1 item in results
- All 9 metadata fields populated
- Timestamp shows current date

### Test Case 2 Results
- Multiple files extracted
- ~10 items in results
- Each with different file extensions
- Size range: 0 to 600+ bytes
- Demonstrates batching capability

### Test Case 3 Results
- Edge case handling
- 1 item (empty file)
- File size = 0
- No errors in metadata extraction
- Shows graceful empty file handling

## Verification Checklist

- [ ] All 10 test files created
- [ ] Each file has unique metadata
- [ ] Test Case 1 extracts single file correctly
- [ ] Test Case 2 processes all 10 files
- [ ] Test Case 3 handles empty file correctly
- [ ] All metadata fields extracted (9 fields per file)
- [ ] Timestamps show different times for different files
- [ ] Results saved as JSON files
- [ ] No duplicate outputs across test cases

## Important Notes

1. **File Timing**: Files may have the same created/modified times if created in bulk.
   Solution: Use file content to ensure uniqueness.

2. **Permission Issues**: On Windows, all files have read permissions.
   Solution: Use proper error handling in extraction tool.

3. **Size Variations**: Actual file sizes may vary slightly.
   Solution: Metadata should reflect actual file sizes.

4. **Empty File Handling**: sample_05_empty.txt must be truly empty (0 bytes).
   Solution: Created as empty to test edge case properly.

## Test Data Quality

✓ File types cover wide range of formats
✓ File sizes vary from 0 bytes to 600+ bytes
✓ Each file has unique identification markers
✓ Content is suitable for metadata extraction demo
✓ No malicious or corrupted files
✓ All files are human-readable and safe

---

Created: 2026-03-29
Project: SKCT_727823tucy023_metadata_extractor
Student: S Kishore
Roll Number: 727823tucy023
