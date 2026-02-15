import re
import pandas as pd


def add_virtual_column(df,role,new_column):
    if not re.fullmatch (r'[a-zA-Z_]+', new_column):
        return pd.DataFrame()
    for column in df.columns:
        if not re.fullmatch (r'[a-zA-Z_]+', str(column)):
            return pd.DataFrame()

    if not re.fullmatch (r'[a-zA-Z_\+\-\*\s]+', role):
        return pd.DataFrame()
    used_columns = re.findall (r'[a-zA-Z_]+', role)
    for column in used_columns:
        if column not in df.columns:
            return pd.DataFrame()
    try:
        new_df = df.copy()
        new_df[new_column] = df.eval(role)

        return new_df
    except:
        return pd.DataFrame()
