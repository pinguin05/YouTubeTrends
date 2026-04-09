import requests
import json
import pandas as pd


def get_yt_trends(month) -> pd.DataFrame:
    resp = requests.get("http://data_server:8000/youtube_trends", params={'month': month})
    resp.raise_for_status()
    return pd.DataFrame(resp.json())


def load_data(execution_date=None):
    print(execution_date)
    df = get_yt_trends(execution_date)
    path = '/tmp/yt_trends.parquet'
    df.to_parquet(path=path, index=False)
    return path


if __name__=='__main__':
    print(get_yt_trends(3).head())