import json
import csv
import boto3

s3 = boto3.client('s3')

def lambda_handler(event, context):

    source_bucket = 'bld-tseed-workshop-input-q1-i'
    source_key = 'danna_villanueva/sample_users.csv'

    target_bucket = 'bld-tseed-workshop-output-q1-i'
    target_prefix = 'danna_villanueva/'

    # Leer archivo CSV desde S3
    response = s3.get_object(Bucket=source_bucket, Key=source_key)
    content = response['Body'].read().decode('utf-8').splitlines()

    reader = csv.DictReader(content)

    json_objects = []

    for i, row in enumerate(reader):
        # Convertir fila a JSON
        json_obj = row
        json_objects.append(json_obj)

        # OPCIÓN 1: guardar cada fila como archivo independiente
        s3.put_object(
            Bucket=target_bucket,
            Key=f"{target_prefix}row_{i}.json",
            Body=json.dumps(json_obj)
        )

    return {
        'statusCode': 200,
        'body': 'Procesamiento completado'
    }
