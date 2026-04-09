import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor


def model_training(path: str):
    df = pd.read_parquet(path=path)

    X = df.drop(columns=["views", "title", "channel_title", "likes", "dislikes", "comment_count", "comments_disabled", "video_error_or_removed", "video_id"], errors="ignore")
    y = df["views"]
    model = RandomForestRegressor()

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model.fit(X_train, y_train)
    print(f"Model R^2 score: {model.score(X_test, y_test)}")

    with open("models/model.pkl", "wb") as f:
        pickle.dump(model, f)