import pandas as pd
from sklearn.preprocessing import StandardScaler


def preproccess_data(path:str):
    df = pd.read_parquet(path)

    df = df[df.views < 1500000]
    df = df[df.dislikes < 8750]
    df = df[df.likes < 100000]
    df = df[df.comment_count < 10000]

    numeric_cols = df.select_dtypes(include=['number']).drop(columns=["views"], errors="ignore").columns
    scaler = StandardScaler()
    df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

    path = '/tmp/standartized_yt.parquet'
    df.to_parquet(path=path)
    return path