import os
import boto3
import pandas as pd
import awswrangler as wr
from dotenv import load_dotenv

load_dotenv()

access = os.getenv('ACCESS_KEY')
secret = os.getenv('SECRET_KEY')
region = os.getenv('REGION')

bucket = "retalio-data-raw"

session = boto3.Session(
    aws_access_key_id=access,
    aws_secret_access_key=secret,
    region_name=region
)

datasets = {
    "products": "data_sources/product_v2.csv",
    "customers": "data_sources/customer_v2.csv",
    "sales": "data_sources/sales_v2.csv"
}

for name, path in datasets.items():
    if os.path.exists(path):
        df = pd.read_csv(path, encoding='latin1')
        wr.s3.to_parquet(
            df=df,
            path=f"s3://{bucket}/raw/{name}",
            index=False,
            mode="overwrite",
            dataset=True,
            boto3_session=session
        )
    else:
        print("path does not exist")
