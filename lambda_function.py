import json
from datetime import datetime, timedelta

def lambda_handler(event, context):

    # Convert UTC to IST (UTC + 5:30)
    ist_time = datetime.utcnow() + timedelta(hours=5, minutes=30)

    for record in event['Records']:

        bucket = record['s3']['bucket']['name']
        file_name = record['s3']['object']['key']
        file_size = record['s3']['object']['size']

        log_data = {
            "timestamp": str(ist_time),
            "bucket": bucket,
            "file_name": file_name,
            "file_size": file_size,
            "status": "UPLOADED"
        }

        print(json.dumps(log_data))

    return {
        "statusCode": 200,
        "body": json.dumps("Success")
    }