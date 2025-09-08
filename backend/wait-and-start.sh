#!/bin/sh
# Espera o LocalStack ficar pronto e depois inicia o Flask



echo ""

echo "LocalStack pronto! Criando tabela Notes (se não existir)..."

# Cria a tabela Notes no DynamoDB se não existir
python3 - <<END
import boto3, os

dynamodb_endpoint = os.environ.get("DYNAMODB_ENDPOINT", "http://localstack:4566")

dynamodb = boto3.resource(
    'dynamodb',
    endpoint_url=dynamodb_endpoint,
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)

existing_tables = dynamodb.tables.all()
if "Notes" not in [t.name for t in existing_tables]:
    dynamodb.create_table(
        TableName="Notes",
        KeySchema=[{"AttributeName": "id", "KeyType": "HASH"}],
        AttributeDefinitions=[{"AttributeName": "id", "AttributeType": "S"}],
        BillingMode="PAY_PER_REQUEST"
    )
END

echo "Tabela criada! Iniciando backend..."
flask run --host=0.0.0.0
