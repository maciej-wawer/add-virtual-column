import re
import pandas as pd


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    if not re.fullmatch(r"[A-Za-z_]+", new_column):
        return pd.DataFrame([])

    for col in df.columns:
        if not re.fullmatch(r"[A-Za-z_]+", col):
            return pd.DataFrame([])

    if not isinstance(role, str):
        return pd.DataFrame([])

    role = role.strip()

    if not re.fullmatch(r"[A-Za-z_+\-* ]+", role):
        return pd.DataFrame([])

    match = re.fullmatch(
        r"\s*([A-Za-z_]+)\s*([\+\-\*])\s*([A-Za-z_]+)\s*",
        role
    )
    if not match:
        return pd.DataFrame([])

    col1, operator, col2 = match.groups()

    if col1 not in df.columns or col2 not in df.columns:
        return pd.DataFrame([])

    try:
        if operator == "+":
            result_series = df[col1] + df[col2]
        elif operator == "-":
            result_series = df[col1] - df[col2]
        elif operator == "*":
            result_series = df[col1] * df[col2]
        else:
            return pd.DataFrame([])
    except Exception:
        return pd.DataFrame([])


    df_result = df.copy()
    df_result[new_column] = result_series

    return df_result
