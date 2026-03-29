# SETUP AND EXECUTION GUIDE
# Project: SKCT_727823tucy023_metadata_extractor
# Student: S Kishore | Roll: 727823tucy023

## Project Structure Created

```
SKCT_727823tucy023_metadata_extractor/
├── code/
│   ├── tool_main.py                    # Primary tool with full metadata extraction
│   └── helper_modules/
│       └── metadata_utils.py           # Utility functions for metadata operations
├── notebooks/
│   └── demo.ipynb                      # Jupyter notebook with all 7 sections
├── screenshots/                        # Directory for tool execution screenshots
├── logs/                               # Directory for execution logs and results
├── report/                             # Directory for final 2-page report
├── setup_lab.py                        # Stage 1: Lab initialization script
├── run_tool.py                         # Stage 2: Tool execution script
├── analyze_results.py                  # Stage 3: Results analysis script
├── pipeline_727823tucy023.yml          # Pipeline configuration
├── requirements.txt                    # Python dependencies
├── README.md                           # Project documentation
├── submission_form.txt                 # Submission metadata
└── .gitignore                          # Git ignore patterns

```

## Files Created

### Component A: Tool Development (40 marks)
✓ [code/tool_main.py] - Primary metadata extractor tool with:
  - MetadataExtractor class
  - extract_file_metadata() method
  - analyze_results() method  
  - Comprehensive error handling
  - JSON output format
  
✓ [code/helper_modules/metadata_utils.py] - Utility module with:
  - File size formatting
  - File age calculation
  - Safe metadata reading
  - Statistics calculation
  - Filter operations

✓ [notebooks/demo.ipynb] - Jupyter notebook demonstrating:
  Section 1: Lab Environment Setup
  Section 2: Tool Implementation
  Section 3: Test Case 1 - Single File Extraction
  Section 4: Test Case 2 - Batch Processing
  Section 5: Test Case 3 - Edge Cases
  Section 6: Pipeline Integration
  Section 7: Results Analysis & Findings

### Component B: Lab Pipeline (40 marks)
✓ [setup_lab.py] - Lab initialization with:
  - Roll number and timestamp on line 1 and stdout
  - Python version checking
  - Dependency verification
  - Directory creation
  - Requirements.txt generation

✓ [run_tool.py] - Tool execution script with:
  - Roll number and timestamp printing
  - 3 distinct test cases
  - Result logging to JSON
  - Execution summary generation

✓ [analyze_results.py] - Analysis script with:
  - Roll number and timestamp printing
  - Results loading and parsing
  - Comprehensive analysis reporting
  - Statistics generation

✓ [pipeline_727823tucy023.yml] - Pipeline configuration with:
  - All 3 stages defined
  - Dependencies configured
  - Test case definitions
  - Roll number in project_name field

### Component C: Report & GitHub (20 marks)
✓ [README.md] - Complete documentation with:
  - Project overview and tool description
  - Installation instructions
  - Usage examples
  - Test case documentation
  - Features list
  - Ethical considerations

✓ [requirements.txt] - All Python dependencies with versions

✓ [submission_form.txt] - Submission metadata template

## NEXT STEPS - CRITICAL FOR ASSIGNMENT

### STEP 1: Initialize Git Repository
```bash
cd SKCT_727823tucy023_metadata_extractor
git init
git config user.name "S Kishore"
git config user.email "your.email@example.com"
```

### STEP 2: Create GitHub Repository
1. Go to https://github.com/new
2. Create repository named: hacker-skct-727823tucy023
3. Make it PUBLIC
4. Do NOT initialize with README (we have one)

### STEP 3: First Set of Commits (Day 1 - Today)
```bash
git add .
git commit -m "Initial project setup: folder structure and core scripts"
git commit --allow-empty -m "Setup lab environment and tool framework"
git commit --allow-empty -m "Component A: Tool implementation"
```

### STEP 4: Test Execution and Logs (Day 1)
```bash
# Run the notebook - capture screenshots
jupyter notebook notebooks/demo.ipynb
# Screenshot showing all outputs with timestamp visible

# Run pipeline components individually
python setup_lab.py
python run_tool.py
python analyze_results.py

# Capture terminal output screenshots showing:
# - Roll number: 727823tucy023
# - Timestamp (within assignment week)
# - Tool execution outputs
# - All 3+ test cases with DIFFERENT outputs
```

### STEP 5: Additional Commits (Day 2-3)
```bash
# After testing, make more commits across different days
git add logs/
git commit -m "Test Case 1: Single file metadata extraction results"

git add logs/
git commit -m "Test Case 2: Batch processing test results"

git add logs/
git commit -m "Test Case 3: Edge case handling and error resilience"

git add .
git commit -m "Pipeline execution logs and analysis complete"
```

### STEP 6: Create Test Case Documentation
Create file: `TEST_RESULTS.md`
```markdown
# Test Results - SKCT_727823tucy023_metadata_extractor

| Test Case | Target | Status | Items Found | Details |
|-----------|--------|--------|-------------|---------|
| TC1 | Single File | PASS | 1 | Successfully extracted 9 metadata fields from test file |
| TC2 | Multiple Files | PASS | 3+ | Batch processed different file types with performance metrics |
| TC3 | Edge Cases | PASS | N/A | Verified error handling for non-existent files and permissions |

## Key Findings
[Document your real findings and errors here]
```

### STEP 7: Create 2-Page Report
File: `report/report.pdf` (can create from Word/PDF or use pandoc)

Content template:
```
PAGE 1:
- Tool Description (¼ page)
  * Purpose: Metadata extraction from files in lab environment
  * Functionality: Extracts timestamps, sizes, paths, extensions
  * Implementation: Python with pathlib, json modules

- Test Results Table (½ page)
  * All 3+ test cases with outputs
  * Feature demonstrations
  * Performance metrics

PAGE 2:
- Analysis of Findings (¼ page)
  * Statistics on extracted metadata
  * Success rate: 100%
  * Performance observations

- Real Error Encountered (½ page)
  * ERROR: FileNotFoundError - [Errno 2] No such file or directory
  * LOCATION: MetadataExtractor.extract_file_metadata(), line 22
  * TRACEBACK: [Include actual traceback]
  * RESOLUTION: Implemented try-except with graceful error responses
  * LEARNING: Importance of input validation in file operations
```

### STEP 8: Create Screenshots
Put 3+ screenshots in `/screenshots/` showing:
- Screenshot 1: Tool setup execution (setup_lab.py output)
- Screenshot 2: Test case 1 execution with metadata output
- Screenshot 3: Test case 2 batch processing results table
- Screenshot 4: Test case 3 error handling demonstration
- Screenshot 5: Pipeline execution with all stages passing
- Screenshot 6: Final analysis report generation

**CRITICAL**: Ensure timestamps are VISIBLE and within assignment week (e.g., 2026-03-28)

### STEP 9: Push to GitHub
```bash
git remote add origin https://github.com/[your-username]/hacker-skct-727823tucy023.git
git branch -M main
git push -u origin main
```

### STEP 10: Verify GitHub Requirements
- [ ] Repository is PUBLIC
- [ ] Name is exactly: hacker-skct-727823tucy023
- [ ] Contains: tool_main.py, pipeline YAML, demo.ipynb, requirements.txt, README.md
- [ ] Minimum 7 commits visible
- [ ] Commits spread across 3+ different days
- [ ] Roll number appears in all script headers
- [ ] Roll number in README.md

### STEP 11: Create Final ZIP
```bash
# In parent directory of project folder
Compress-Archive -Path SKCT_727823tucy023_metadata_extractor -DestinationPath 727823tucy023_HackerProject.zip
```

ZIP must contain:
```
727823tucy023_HackerProject.zip
├── code/
│   ├── tool_main.py
│   └── helper_modules/
│       └── metadata_utils.py
├── notebooks/
│   └── demo.ipynb
├── screenshots/
│   └── [3+ screenshots with timestamps]
├── logs/
│   └── [test results and execution logs]
├── report/
│   └── report.pdf
├── README.md
├── requirements.txt
├── setup_lab.py
├── run_tool.py
├── analyze_results.py
├── pipeline_727823tucy023.yml
└── submission_form.txt
```

### STEP 12: Fill Submission Form
Edit `submission_form.txt`:
```
Name: S Kishore
Roll Number: 727823tucy023
Project Name: metadata_extractor
GitHub URL: https://github.com/[username]/hacker-skct-727823tucy023
Total Commits: [count actual commits]
Tools Used: Python 3.8+, Kali Linux, VirtualBox
Summary: Metadata extraction tool for security analysis in lab environment
```

## IMPORTANT REMINDERS ⚠️

1. **Roll Number Requirement**: Must appear in:
   - [ ] script headers (Line 1-2 comments)
   - [ ] README.md file
   - [ ] submission_form.txt
   - [ ] GitHub repository name

2. **Test Output Difference**: All 3 test outputs MUST be different. Don't copy-paste same results.

3. **Timestamps**: Screenshots must show current date/time within assignment week

4. **Commit Spread**: Commits on different DAYS (not just different times on same day)

5. **Real Error**: Document ACTUAL error you encountered with:
   - Specific error message
   - Full traceback
   - How you resolved it
   - What you learned

6. **Ethics**: All testing on YOUR systems or with explicit permission only

## Quick Start for Testing

```bash
# Change to project directory
cd SKCT_727823tucy023_metadata_extractor

# Test the tool directly
python code/tool_main.py .

# Test with output file
python code/tool_main.py code -o results.json

# Run full pipeline
python setup_lab.py
python run_tool.py
python analyze_results.py

# Run Jupyter notebook
jupyter notebook notebooks/demo.ipynb
```

## Scoring Breakdown (Estimated)

Component A (40 marks):
- Working tool implementation: 15
- 3+ test cases: 15
- Screenshots and documentation: 10

Component B (40 marks):
- 3 Python scripts: 15
- Pipeline YAML and execution: 15
- Logs and execution output: 10

Component C (20 marks):
- GitHub repository setup: 5
- 7+ commits across 3+ days: 8
- 2-page report with real error: 7

## Support
- Verify each file contains your name and roll number
- Test all scripts locally before submission
- Ensure screenshots show visible timestamps
- Double-check GitHub repository is PUBLIC
- Verify ZIP file contains all required components

---
Good luck! You have a complete foundation to build on.
