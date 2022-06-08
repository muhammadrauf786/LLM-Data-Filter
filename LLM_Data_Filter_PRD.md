# Product Requirements Document (PRD)

**Project Title:** Day 088 - LLM Data Filter
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** Data Scientists, General Users.

## 1. Executive Summary & Objective
Writing complex Pandas filtering logic (`df[(df['age'] > 30) & (df['city'].isin(['NY', 'LA']))]`) is unintuitive for non-programmers. The "LLM Data Filter" allows users to query their CSV using natural language ("Show me all customers over 30 living in NY or LA") and translates it into strict Pandas filtering masks.

## 2. Core Features & Capabilities
- **Natural Language Parsing:** Translates English requests into boolean Pandas masks.
- **Dry-Run Output:** Prints the generated Python code to the terminal before executing it, serving as an educational tool for learning Pandas.
- **Dynamic Export:** Saves the filtered subset to a new `filtered_results.csv`.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Natural Language to Code.
- **Argument Parsing:** `sys.argv`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_088_LLM_Data_Filter/
├── Day_088_LLM_Data_Filter_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── query_parser.py
│   └── filter_applier.py
└── tests/
    ├── __init__.py
    └── test_filters.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Educational/Utility" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init LLM Data Filter`.
  - **Commit 2:** Message: `Add NLP to Pandas boolean mask generation`.
  - **Commit 3:** Message: `Add safe evaluation context and CSV export`.

## 5. Security & Edge Cases
- **Eval Risks:** Standard `eval()` is dangerous. The filter application must use `pandas.eval()` or strictly check the generated string for malicious code.
