import pandas as pd
from typing import List, Optional
from airflow.providers.postgres.hooks.postgres import PostgresHook
from sqlalchemy import MetaData, Table
from sqlalchemy.dialects.postgresql import insert


def save_df_to_postgres(
    df: pd.DataFrame,
    table_name: str,
    postgres_conn_id: str = 'my_postgres',
    schema: str = None,
    if_exists: str = 'replace',
    index: bool = False,
    chunksize: int = 1000,
    unique_columns: Optional[List[str]] = None,
    **to_sql_kwargs
):
    hook = PostgresHook(postgres_conn_id=postgres_conn_id)
    engine = hook.get_sqlalchemy_engine()

    if unique_columns is not None:
        df = df.drop_duplicates(subset=unique_columns)
    else:
        df = df.drop_duplicates()

    if if_exists == 'append' and unique_columns:
        metadata = MetaData()
        table = Table(table_name, metadata, autoload_with=engine, schema=schema)
        rows = df.to_dict(orient='records')
        if rows:
            stmt = insert(table).values(rows)
            stmt = stmt.on_conflict_do_nothing(index_elements=unique_columns)
            with engine.begin() as conn:
                conn.execute(stmt)
    else:
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists=if_exists,
            index=index,
            chunksize=chunksize,
            method='multi',
            **to_sql_kwargs
        )

    engine.dispose()


def save_parquet(path: str, table: str, unique_columns: Optional[List[str]] = None):
    save_df_to_postgres(
        pd.read_parquet(path=path),
        table,
        unique_columns=unique_columns,
    )