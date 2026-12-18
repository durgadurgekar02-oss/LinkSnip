
import json
import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("links")

def lambda_handler(event, context):
    try:
        path_parameters = event.get("pathParameters") or {}
        code = path_parameters.get("code")

        if not code:
            return {
                "statusCode": 400,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps({"error": "Short code is required"})
            }

        result = table.update_item(
            Key={"code": code},
            UpdateExpression="ADD clicks :one",
            ExpressionAttributeValues={":one": 1},
            ConditionExpression="attribute_exists(#c)",
            ExpressionAttributeNames={"#c": "code"},
            ReturnValues="ALL_NEW"
        )

        item = result["Attributes"]

        return {
            "statusCode": 302,
            "headers": {
                "Location": item["longUrl"],
                "Cache-Control": "no-store"
            },
            "body": ""
        }

    except ClientError as e:
        if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return {
                "statusCode": 404,
                "headers": {"Content-Type": "application/json"},
                "body": json.dumps({"error": "Short URL not found"})
            }

        print(str(e))

        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "error": "Unable to redirect. Please try again later."
            })
        }

    except Exception as e:
        print(str(e))

        return {
            "statusCode": 500,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "error": "Unable to redirect. Please try again later."
            })
        }
