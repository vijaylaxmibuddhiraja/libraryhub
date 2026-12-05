# Lambda: libraryhub-get-book-by-id
# Route:  GET /books/{id}
# Returns one book by its id, or 404 if it does not exist.

import json
import boto3

# Connect to the DynamoDB table
table = boto3.resource("dynamodb").Table("libraryhub-books")

def lambda_handler(event, context):
    # The id comes from the URL
    book_id = event["pathParameters"]["id"]

    # Look for the book with this id
    result = table.get_item(Key={"id": book_id})

    # If there is no book with this id, answer 404
    if "Item" not in result:
        return {
            "statusCode": 404,
            "body": json.dumps({"message": "Book not found"})
        }

    # Otherwise, send the book back
    return {
        "statusCode": 200,
        "body": json.dumps(result["Item"])
    }
