import re
import pandas as pd

def _is_valid_label(label: str) -> bool:
    return bool(re.fullmatch(r'[a-zA-Z_]+', str(label)))

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    if not _is_valid_label(new_column):
        return pd.DataFrame([])

    if not all(_is_valid_label(col) for col in df.columns):
        return pd.DataFrame([])

    if not re.fullmatch(r'^\s*[a-zA-Z_]+(?:\s*[\+\-\*]\s*[a-zA-Z_]+)+\s*$', str(role)):
        return pd.DataFrame([])

    columns_in_role = re.findall(r'[a-zA-Z_]+', str(role))
    
    if not columns_in_role or not all(col in df.columns for col in columns_in_role):
        return pd.DataFrame([])

    try:
        df_result = df.copy()
        df_result[new_column] = df_result.eval(role)
        return df_result
    except Exception:
        return pd.DataFrame([])