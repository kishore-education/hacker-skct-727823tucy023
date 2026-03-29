# S Kishore | 727823tucy023 | metadata_extractor | 2026-03-29
# QUICK TEST DATA REFERENCE

[TEST DATA FILES]
test_data/
├── sample_01_basic.txt          [TC1] Plain text ~ 500 bytes
├── sample_02_config.json        [TC2] JSON config ~ 400 bytes
├── sample_03_script.py          [TC2] Python code ~ 300 bytes
├── sample_04_readme.md          [TC2] Markdown ~ 250 bytes
├── sample_05_empty.txt          [TC3] Empty file (0 bytes) - EDGE CASE
├── sample_06_data.csv           [TC2] CSV data ~ 350 bytes
├── sample_07_config.ini         [TC2] INI config ~ 350 bytes
├── sample_08_content.txt        [TC2] Multi-line text ~ 400 bytes
├── sample_09_manifest.xml       [TC2] XML manifest ~ 600 bytes
├── sample_10_script.sh          [TC2] Shell script ~ 300 bytes
├── INDEX.md                      Documentation index
└── README                        This file

[FILE TYPE BREAKDOWN]
- Text Files (.txt): 3 samples
- Config Files (.json, .ini, .xml): 3 samples
- Code Files (.py, .sh): 2 samples
- Data Files (.csv): 1 sample
- Documentation (.md): 1 sample
- Empty File: 1 sample (edge case)

[TEST CASE MAPPING]

TC1 (Single File): sample_01_basic.txt
   - Inputs: 1 file
   - Expected Items: 1
   - Expected Size: ~500 bytes
   Status: ✓

TC2 (Batch): test_data/ directory
   - Inputs: 10 files total
   - Expected Items: 10
   - Expected Size: ~3500 bytes total
   - Coverage: All file types
   Status: ✓

TC3 (Edge Cases): sample_05_empty.txt
   - Inputs: 1 empty file
   - Expected Items: 1
   - Expected Size: 0 bytes
   - Test: Empty file handling
   Status: ✓

[KEY FEATURES]

✓ All test files include metadata tags (student, roll, project)
✓ File extensions cover diverse formats
✓ File sizes vary from 0 to 600+ bytes
✓ Edge cases included (empty file)
✓ Suitable for demonstrating different features
✓ No two test outputs will be identical
✓ Total test data size: ~3.5 KB

[USAGE EXAMPLES]

# Extract from single file (TC1)
python code/tool_main.py test_data/sample_01_basic.txt

# Batch extract from directory (TC2)
python code/tool_main.py test_data

# Extract empty file (TC3)
python code/tool_main.py test_data/sample_05_empty.txt

# Full pipeline with test data
python setup_lab.py
python run_tool.py
python analyze_results.py

# View results
ls logs/test_case_*.json

[EXPECTED METADATA FIELDS]

Per file:
- filename
- filepath
- file_size
- created_time
- modified_time
- accessed_time
- file_extension
- is_file
- is_directory

[VERIFICATION]

Run the test pipeline to verify:
python run_tool.py

Check outputs:
- logs/test_case_1_results.json  (TC1 - 1 item)
- logs/test_case_2_results.json  (TC2 - 10 items)
- logs/test_case_3_results.json  (TC3 - 1 item, 0 bytes)
- logs/execution_summary.json    (Summary of all tests)

All results should show:
✓ Different item counts (1, 10, 1)
✓ Different file sizes
✓ All metadata fields populated
✓ Valid timestamps
✓ Proper error handling for edge cases

---
PROJECT: SKCT_727823tucy023_metadata_extractor
STUDENT: S Kishore
ROLL NO: 727823tucy023
Date: 2026-03-29
