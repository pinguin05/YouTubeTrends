import pandas as pd

from datetime import datetime
from fastapi import FastAPI

app = FastAPI()

df = pd.read_csv('RUvideos.csv', encoding='utf-8', encoding_errors='replace')

df = df[pd.to_datetime(df.publish_time).dt.year == 2018]
df = df.drop(['description'], axis=1)
df = df.fillna(0)

@app.get('/youtube_trends')
async def get_youtube_trends_df(month: int = datetime.now().month):
    dff = df[pd.to_datetime(df.publish_time).dt.month == month]
    return dff.to_dict(orient='records')