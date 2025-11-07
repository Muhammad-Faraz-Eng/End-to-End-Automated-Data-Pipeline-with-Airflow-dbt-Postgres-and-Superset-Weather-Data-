from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.docker.operators.docker import DockerOperator
from datetime import datetime, timedelta
from docker.types import Mount
import sys

# Add parent folder to path
sys.path.append('/opt/airflow')

def safe_main_callable():
    from api_request.insert_records import main
    return main()

default_args = {
    'owner': 'airflow',
    'description': 'A DAG to Orchestrate Data',
    'start_date': datetime(2025, 11, 6),
    'catchup': False
}

with DAG(
    dag_id='weather_api_dbt_orchestrator_v1.1',
    default_args=default_args,
    schedule=timedelta(minutes=1),
) as dag:
    
    task1 = PythonOperator(
        task_id='ingest_data_task',
        python_callable=safe_main_callable,
    )

    task2 = DockerOperator(
        task_id='transform_data_task',
        image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
        command='run',
        working_dir='/usr/app',
        mounts=[
            Mount(
                source="D:\Data Engineering\Practice\Airflow X Dbt X Postgres\dbt\my_project",
                target="/usr/app",
                type="bind",
            ),
            Mount(
                source="D:\Data Engineering\Practice\Airflow X Dbt X Postgres\dbt",
                target="/root/.dbt",
                type="bind",
            )
        ],
        docker_url='unix:///var/run/docker.sock',
        network_mode='airflowxdbtxpostgres_my-network',
        auto_remove="success"
    )

task1 >> task2