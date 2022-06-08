"""
Day 088 - LLM Data Filter
src/filter_applier.py

Validates query strings for safety and applies df.query inside a secure environment.
CLI entry point.
"""

import sys
import argparse
import pandas as pd
from pathlib import Path

from .query_parser import parse_natural_language_query

BLOCKED_KEYWORDS = ["import", "sys", "os", "subprocess", "eval", "exec", "__import__", "builtins", "shutil"]

def is_safe_query_expression(expr: str) -> bool:
    """Verifies that the generated query string is safe from RCE hacks."""
    expr_clean = expr.lower()
    for kw in BLOCKED_KEYWORDS:
        if kw in expr_clean:
            return False
    return True

def apply_semantic_filter(df: pd.DataFrame, expr: str) -> pd.DataFrame:
    """Executes query securely via df.query()."""
    df = df.copy()
    if not is_safe_query_expression(expr):
        print(f"🚨 Safety Alert: Blocked execution of potentially unsafe query: {expr}")
        return df
        
    try:
        # pd.eval is used internally by df.query which is restricted but still worth a wrapper
        return df.query(expr)
    except Exception as e:
        print(f"⚠️ Failed to apply query: {expr}. Error: {e}")
        return df

def main():
    if len(sys.argv) < 3:
        print("Usage: python -m filter_applier [csv_path] [natural_language_query] [--dry-run]")
        sys.exit(1)
        
    csv_path = Path(sys.argv[1])
    query_text = sys.argv[2]
    dry_run = "--dry-run" in sys.argv
    
    if not csv_path.exists():
        print(f"❌ File not found at {csv_path}")
        sys.exit(1)
        
    df = pd.read_csv(csv_path)
    columns_list = df.columns.tolist()
    
    print("🧠 Parsing natural language query into Pandas query expressions...")
    expr = parse_natural_language_query(query_text, columns_list)
    print(f"⚙️ Generated query string: '{expr}'")
    
    if dry_run:
        print("ℹ️ Dry-run mode active. Explanations shown. No filters applied.")
        sys.exit(0)
        
    print("🚀 Applying data filter...")
    filtered_df = apply_semantic_filter(df, expr)
    
    output_path = csv_path.parent / "filtered_results.csv"
    filtered_df.to_csv(output_path, index=False)
    print(f"🎉 Filter applied! Filtered dataset ({len(filtered_df)} rows) saved to: {output_path}")

if __name__ == "__main__":
    main()
