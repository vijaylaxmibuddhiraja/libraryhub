# Lambda: libraryhub-get-books
# Route:  GET /books
# Returns all books from the DynamoDB table.

import json
import boto3

# Connect to the DynamoDB table
table = boto3.resource("dynamodb").Table("libraryhub-books")

def lambda_handler(event, context):
    # Read all books from the table
    result = table.scan()
    books = result["Items"]

    # Send the books back as JSON
    return {
        "statusCode": 200,
        "body": json.dumps(books)
    }
