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