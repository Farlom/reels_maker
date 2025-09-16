from airflow import DAG

# from airflow.operators.python_operator import PythonOperato
# from airflow.operators.python import PythonOperator
# import airflow.operators.py
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta


def load_from_dfs_to_hdfs():
    import os

    os.environ[ "JAVA_HOME" ] = "/usr/lib/jvm/java-17-openjdk-amd64"
    os.environ[ "PATH" ] = os.environ[ "JAVA_HOME" ] + "/bin:" + os.environ[ "PATH" ]

    from pyspark.sql import SparkSession
    import time , subprocess

    # (необязательно) проверка
    subprocess.run([ os.path.join(os.environ[ "JAVA_HOME" ] , "bin" , "java") , "-version" ])
    print("JAVA_HOME:" , os.environ.get("JAVA_HOME"))

    spark = (SparkSession.builder
             .appName("hdfs-check")
             .config("spark.hadoop.fs.defaultFS" , "hdfs://localhost:8020")
             .config("spark.hadoop.dfs.client.use.datanode.hostname" , "true")
             .getOrCreate())

    sc = spark.sparkContext
    hconf = sc._jsc.hadoopConfiguration()

    base = f"hdfs://localhost:8020/user/oem/VIDEOS"

    hdfs_dir = "/user/oem/VIDEOS"
    local_src = "/home/oem/Загрузки/Telegram Desktop/video.mp4"  # <-- поменяй на свой путь
    hdfs_dst = hdfs_dir + "/video.mp4"
    Path = sc._jvm.org.apache.hadoop.fs.Path
    fs = sc._jvm.org.apache.hadoop.fs.FileSystem.get(hconf)
    # Создадим папку, если её нет
    fs.mkdirs(Path(hdfs_dir))

    # Копирование (overwrite=True)
    overwrite = True
    fs.copyFromLocalFile(False , overwrite , Path(local_src) , Path(hdfs_dst))
    print(f"OK: {local_src} -> hdfs://localhost:8020{hdfs_dst}")

    # Проверим, что файл на месте
    for status in fs.listStatus(Path(hdfs_dir)):
        print("HDFS:" , status.getPath().toString())

    spark.stop()

with DAG(
    dag_id="loader_to_hdfs_from_dfs",
    start_date=datetime(2024, 1, 1),
    schedule=None,          # поставь cron, если нужно планирование
    catchup=False,
    tags=["local","hdfs"],
) as dag:
    run_loader = PythonOperator(
        task_id="load_from_dfs_to_hdfs",
        python_callable=load_from_dfs_to_hdfs,
    )

    run_loader


#cat ~/airflow/simple_auth_passwords.json


# kill pkill -f "airflow .*(api-server|scheduler|dag-processor|triggerer)" 2>/dev/null || true


#start 
# airflow dag-processor &
#
# # 2) планировщик
# airflow scheduler &
#
# # 3) API-сервер (заменяет старый webserver)
# airflow api-server --port 8090 &
# # при необходимости: export AIRFLOW__API_AUTH__JWT_SECRET=... (если ещё не задан)