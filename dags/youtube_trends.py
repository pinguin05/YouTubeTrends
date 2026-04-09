from datetime import datetime
from airflow.decorators import dag, task

from src.load_data import load_data
from src.feature_tunning import feature_tunning
from src.preprocesing import preproccess_data
from src.pretrain_tunning import pretrain_tunning
from src.model_training import model_training
from src.storage import save_parquet


@dag(
    dag_id="youtube_trends",
    start_date=datetime.now(),
    schedule=None,
    catchup=False,
)
def youtube_trends():
    
    @task
    def data_loader():
        return load_data()

    @task
    def feature_tunner(path: str):
        return feature_tunning(path=path)

    @task
    def postgres_saver(path: str, table: str):
        save_parquet(path=path, table=table)

    @task
    def preproccessing(path: str):
        return preproccess_data(path)

    @task
    def pretrain_tunner(path: str):
        return pretrain_tunning(path)

    @task
    def model_trainer(path: str):
        model_training(path)

    path = feature_tunner(data_loader())
    postgres_saver(path, "raw_data")
    path = preproccessing(path)
    postgres_saver(path, "scaled_data")
    path = pretrain_tunner(path)
    model_trainer(path)
    

dag = youtube_trends()