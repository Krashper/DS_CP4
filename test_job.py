from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("TestClusterJob") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

data = list(range(1, 101))
rdd = spark.sparkContext.parallelize(data, numSlices=4)

total = rdd.reduce(lambda a, b: a + b)
count = rdd.count()

print(f"\n=== Результат ===")
print(f"Сумма 1..100 = {total}")
print(f"Количество элементов = {count}")
print(f"Воркеров: {spark.sparkContext.defaultParallelism}")
print("=================\n")

spark.stop()
