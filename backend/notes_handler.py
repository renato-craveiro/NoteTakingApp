from flask import Flask, request, jsonify
from flask_cors import CORS  # <--- Importar
import boto3
import uuid
import os

dynamodb_endpoint = os.environ.get("DYNAMODB_ENDPOINT", "http://localhost:4566")


app = Flask(__name__)
CORS(app)  # <--- Habilitar CORS para todas as rotas

# Conectar com DynamoDB local
dynamodb = boto3.resource(
    'dynamodb',
    endpoint_url=dynamodb_endpoint,
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)
table = dynamodb.Table("Notes")

@app.route("/notes", methods=["GET"])
def get_notes():
    response = table.scan()
    return jsonify(response.get("Items", []))

@app.route("/notes", methods=["POST"])
def create_note():
    data = request.json
    note = {
        "id": str(uuid.uuid4()),
        "title": data.get("title", ""),
        "content": data.get("content", "")
    }
    table.put_item(Item=note)
    return jsonify(note), 201

@app.route("/notes/<note_id>", methods=["DELETE"])
def delete_note(note_id):
    try:
        table.delete_item(
            Key={"id": note_id}
        )
        return jsonify({"message": "Nota deletada com sucesso"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
