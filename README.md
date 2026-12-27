# LLM Data Filter: Plain English To Pandas Filter

A command line sketch that loads a CSV, asks a model for a pandas query expression from a plain English request, prints the expression, applies it, and saves the filtered subset.

Write-up with honest limits: https://muhammadrauf.com/llm-data-filter-natural-language-pandas-filter/

## Honest scope

- The skeleton is real: CSV loading through pandas, temperature zero expression generation with column names and one example, expression printed before applying, dataframe query method instead of raw eval, dry run flag, input file existence check.
- Every failure exports everything. Blocked, broken, empty and missing column expressions all return the full dataframe, verified directly, and the main function writes it with a success message. A filter failing open is a data sharing risk. Check the row count before sending any export.
- The safety checker is a substring blocklist. Verified directly: a cost column, a Boston value and a position column are all blocked because they contain the letters os, while dunder class access and column method calls pass the checker. Use an allowlist grammar instead.
- Missing key silently substitutes a hardcoded age over thirty filter, whatever the request asked. No age column means the full dataset exports as success. Model failure returns an empty expression, then the full export. No label in the file or success message.
- Only column names are sent to the model. No types, sample values, category spellings or quoting rules for headers with spaces, so wrong guesses return zero rows as success with no sanity warning. Column names and request go to a third party provider with no terminal notice. Model name hardcoded, no timeout, retry or cost ceiling.
- Dry run is checked after the model call, so it still bills, and the promised explanation is never generated. No approval step before executing, no cache, hand rolled arguments with an unused parser import, usage path broken by the relative import, fixed output filename overwrites silently and can overwrite the input itself.
- The test file imports the applier as a top level module, but the applier uses a relative import, so the import fails before any assertion runs, verified directly. Pytest is listed as a runtime dependency with no upper bounds.

## Installation

```bash
git clone https://github.com/muhammadrauf786/LLM-Data-Filter.git
cd LLM-Data-Filter
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.filter_applier customers.csv "customers over 30 in NY or LA" --dry-run
```

## Usage

Use it on a copy of a small, non sensitive file. Read the printed expression, then open the export and check the row count against the request before trusting or sending it, especially after any warning line. Do not use it on customer data until the fail open export is fixed.

## Testing

Syntax checks passed on all three Python files on 28 December 2026. The safety checker and filter logic were executed directly against eleven expressions. The existing pytest suite was not run because pytest is not installed in this check and its import path fails on the relative import. No terminal session or model was run. This README is based on a static trace plus those direct checks.

## Build order

1. Fail closed: blocked or broken means no file, failure exit.
2. Remove the silent age substitution, stop on missing key.
3. Allowlist grammar for expressions, no attribute access.
4. Send types, category values and quoting rules.
5. Row counts before and after, warn on zero or all.
6. Real argument parsing, correct usage path.
7. Dry run before billing, approval before executing.
8. Output path option, never overwrite silently.
9. Preview sample rows before writing the export.
10. Fix the test import, add failure path tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Treat generated expressions as untrusted input until the checker is a real grammar.

## License

MIT, see [LICENSE](LICENSE).
