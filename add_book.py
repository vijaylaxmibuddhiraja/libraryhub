# Lambda: libraryhub-add-book
# Route:  POST /books
# Saves a new book in the DynamoDB table and returns it with its new id.

import json
import uuid
import boto3

# Connect to the DynamoDB table
table = boto3.resource("dynamodb").Table("libraryhub-books")

def lambda_handler(event, context):
    # The book data comes as JSON text in the request body
    book = json.loads(event["body"])

    # Give the book a new unique id
    book["id"] = str(uuid.uuid4())

    # Save the book in the table
    table.put_item(Item=book)

    # Send the saved book back
    return {
        "statusCode": 201,
        "body": json.dumps(book)
    }
