import json
import boto3
import os
from datetime import datetime

# ✅ Correct endpoint for LocalStack (inside Docker)
dynamodb = boto3.resource(
    'dynamodb',
    endpoint_url="http://localstack:4566"
)

def handler(event, context):
    print(json.dumps(event))

    table_name = os.environ.get('TABLE_NAME', 'transactions-dev')
    table = dynamodb.Table(table_name)

    for record in event.get('Records', []):
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']

        transaction_id = f"{key}-{datetime.utcnow().isoformat()}"

        table.put_item(
            Item={
                'TransactionID': transaction_id,
                'Bucket': bucket,
                'ObjectKey': key,
                'Status': 'PROCESSED'
            }
        )

        print(f"Processed {key}")

    return {"status": "success"}