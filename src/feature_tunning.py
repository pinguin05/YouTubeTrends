import pandas as pd


def feature_tunning(path:str):
    df = pd.read_parquet(path=path)

    df = df.drop(['thumbnail_link', 'video_error_or_removed', 'ratings_disabled', 'description'], axis=1, errors="ignore")
    df['trending_date'] = pd.to_datetime(df['trending_date'], format='%y.%d.%m')
    df['publish_time'] = pd.to_datetime(df['publish_time'])
    df['publish_year'] = df.publish_time.dt.year
    df['publish_weekday'] = df.publish_time.dt.weekday
    df['publish_hour'] = df.publish_time.dt.hour

    df['trend_delta'] = pd.to_datetime(df.trending_date).dt.date - df.publish_time.dt.date
    df['trend_delta'] = pd.to_timedelta(df['trend_delta']).dt.days

    df['trending_year'] = df.trending_date.dt.year
    df['trending_weekday'] = df.trending_date.dt.weekday
    df['trending_hour'] = df.trending_date.dt.hour

    df = df.drop(['publish_time', 'trending_date'], axis=1)

    df.to_parquet(path=path, index=False)
    return path