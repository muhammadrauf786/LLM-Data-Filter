import sys
import pandas as pd
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from filter_applier import is_safe_query_expression, apply_semantic_filter

def test_query_expression_safety():
    assert is_safe_query_expression("age > 30 and city == 'NY'") is True
    assert is_safe_query_expression("import os; os.system('echo test')") is False
    assert is_safe_query_expression("df.apply(lambda x: eval('1+1'))") is False

def test_apply_semantic_filter():
    df = pd.DataFrame({
        "age": [25, 35, 40],
        "city": ["NY", "LA", "NY"]
    })
    
    expr = "age > 30 and city == 'NY'"
    res = apply_semantic_filter(df, expr)
    
    assert len(res) == 1
    assert res.iloc[0]["age"] == 40
