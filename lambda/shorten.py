
import json
import secrets
import string
import re
import boto3
from datetime import datetime, timezone
from urllib.parse import urlparse
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("links")

API_HOST = "ufxkq66v92.execute-api.ap-south-1.amazonaws.com"
MAX_URL_LENGTH = 2048


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body)
    }


def save_link(code, url):
    table.put_item(
        Item={
            "code": code,
            "longUrl": url,
            "createdAt": datetime.now(
                timezone.utc
            ).isoformat(),
            "clicks": 0
        },
        ConditionExpression="attribute_not_exists(#c)",
        ExpressionAttributeNames={"#c": "code"}
    )


def lambda_handler(event, context):
    try:
        body = event.get("body") or {}

        if isinstance(body, str):
            body = json.loads(body)

        if not isinstance(body, dict):
            return response(400, {
                "error": "Invalid request body"
            })

        url = body.get("url")

        if not isinstance(url, str) or not url.strip():
            return response(400, {
                "error": "URL is required"
            })

        url = url.strip()

        if len(url) > MAX_URL_LENGTH:
            return response(400, {
                "error": "URL is too long"
            })

        try:
            parsed_url = urlparse(url)

            if (
                parsed_url.scheme not in ("http", "https")
                or not parsed_url.hostname
            ):
                return response(400, {
                    "error": "URL must start with http:// or https://"
                })

        except ValueError:
            return response(400, {
                "error": "Invalid URL"
            })

        if parsed_url.hostname.lower() == API_HOST:
            return response(400, {
                "error": "You cannot shorten your own API URL"
            })

        # Week 4 - Custom Alias

        alias = body.get("alias", "")

        if not isinstance(alias, str):
            return response(400, {
                "error": "Custom alias must be a string"
            })

        alias = alias.strip()

        if alias:

            if not re.fullmatch(r"[A-Za-z0-9-]{3,20}", alias):
                return response(400, {
                    "error": "Custom alias must contain 3-20 letters, numbers or dashes"
                })

            try:
                save_link(alias, url)

                return response(200, {
                    "code": alias
                })

            except ClientError as e:
                error_code = e.response.get(
                    "Error", {}
                ).get("Code")

                if error_code == "ConditionalCheckFailedException":
                    return response(409, {
                        "error": "Custom alias is already taken. Please choose another."
                    })

                raise

        # Generate random short code

        characters = string.ascii_letters + string.digits

        for attempt in range(5):

            code = ''.join(
                secrets.choice(characters) for _ in range(6)
            )

            try:
                save_link(code, url)

                return response(200, {
                    "code": code
                })

            except ClientError as e:
                error_code = e.response.get(
                    "Error", {}
                ).get("Code")

                if error_code == "ConditionalCheckFailedException":
                    continue

                raise

        return response(500, {
            "error": "Could not generate a unique short code. Please try again."
        })

    except (json.JSONDecodeError, TypeError):
        return response(400, {
            "error": "Invalid JSON request"
        })

    except Exception as e:
        print("Error while saving link:", type(e).__name__)

        return response(500, {
            "error": "Unable to create short link. Please try again later."
        })
