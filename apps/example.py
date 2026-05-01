import sys
from random import random
from operator import add
from pyspark.sql import SparkSession

if __name__ == "__main__":
    """
        Usage: pi [partitions]
    """
    spark = SparkSession\
        .builder\
        .appName("PythonPi")\
        .config("spark.eventLog.enabled", "true")\
        .config("spark.eventLog.dir", "/opt/bitnami/spark/spark-events")\
        .getOrCreate()

    partitions = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    n = 100000 * partitions

    def f(_: int) -> float:
        x = random() * 2 - 1
        y = random() * 2 - 1
        return 1 if x ** 2 + y ** 2 <= 1 else 0

    count = spark.sparkContext.parallelize(range(1, n + 1), partitions).map(f).reduce(add)
    print("Pi is roughly %f" % (4.0 * count / n))

    # Keep the session alive for a moment so we can see it in the UI
    import time
    print("Waiting 60 seconds so you can check the Spark UI at http://localhost:4040 or http://localhost:8080")
    time.sleep(60)

    spark.stop()
