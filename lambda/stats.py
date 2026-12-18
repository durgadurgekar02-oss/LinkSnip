import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("links")

def lambda_handler(event, context):
    headers = {"Content-Type": "application/json"}

    try:
        code = (event.get("pathParameters") or {}).get("code")

        if not code:
            return {
                "statusCode": 400,
                "headers": headers,
                "body": json.dumps({
                    "error": "Short code is required"
                })
            }

        result = table.get_item(
            Key={"code": code},
            ConsistentRead=True
        )

        item = result.get("Item")

        if not item:
            return {
                "statusCode": 404,
                "headers": headers,
                "body": json.dumps({
                    "error": "Short URL not found"
                })
            }

        return {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps({
                "code": item["code"],
                "longUrl": item["longUrl"],
                "createdAt": item["createdAt"],
                "clicks": int(item.get("clicks", 0))
            })
        }

    except Exception as e:
        print(str(e))

        return {
            "statusCode": 500,
            "headers": headers,
            "body": json.dumps({
                "error": "Unable to retrieve stats"
            })
        }
