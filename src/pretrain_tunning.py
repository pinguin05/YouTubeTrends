import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer


def clear_text(txt: str):
    return txt.replace('"', "").replace("|", " ").replace("[none]", "")


def pretrain_tunning(path: str) -> str:
    df = pd.read_parquet(path=path)
    df["tags"] = df["tags"].map(clear_text)
    texts = df["tags"].fillna("")

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(texts)

    tfidf_cols = [f"tag_{token}" for token in vectorizer.get_feature_names_out()]
    tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=tfidf_cols, index=df.index)

    result = pd.concat([df.drop(columns=["tags"]), tfidf_df], axis=1)

    result = result.select_dtypes(exclude=['object'])

    result.to_parquet(path, index=False)
    return path