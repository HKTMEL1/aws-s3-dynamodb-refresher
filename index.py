import boto3

# Initialize the DynamoDB resource
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Movies')

def lambda_handler(event, context):
    # Loop through the S3 event records
    for record in event['Records']:
        file_name = record['s3']['object']['key']
        
        # Insert the file name as a movie title into DynamoDB
        table.put_item(
            Item={
                'year': 2024,
                'title': file_name,
                'info': 'Added via S3 Trigger'
            }
        )
        print(f"Successfully added {file_name} to DynamoDB!")
