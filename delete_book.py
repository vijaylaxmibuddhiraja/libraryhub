# Lambda: libraryhub-delete-book
# Route:  DELETE /books/{id}
# Deletes one book by its id, or answers 404 if it does not exist.

import json
import boto3

# Connect to the DynamoDB table
table = boto3.resource("dynamodb").Table("libraryhub-books")

def lambda_handler(event, context):
    # The id comes from the URL
    book_id = event["pathParameters"]["id"]

    # Delete the book, and ask DynamoDB to send back what was deleted
    result = table.delete_item(
        Key={"id": book_id},
        ReturnValues="ALL_OLD"
    )

    # If nothing came back, there was no book with this id
    if "Attributes" not in result:
        return {
            "statusCode": 404,
            "body": json.dumps({"message": "Book not found"})
        }

    # Otherwise, the book was deleted
    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Book deleted", "book": result["Attributes"]})
    }
