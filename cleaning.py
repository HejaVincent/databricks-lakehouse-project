from pyspark.sql import functions as F

def drop_bad_orders(df):
    """Remove rows with no order_id, and duplicates."""
    return df.dropna(subset=["order_id"]).dropDuplicates(["order_id"])

def fix_amount(df):
    """Turn amount into a number. Bad or missing values become 0."""
    return df.withColumn("amount", F.expr("coalesce(try_cast(amount AS double), 0.0)"))