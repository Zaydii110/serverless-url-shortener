import os, json, logging, time, secrets, string
from urllib.parse import urlparse
import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger()
logger.setLevel(logging.INFO)

table = boto3.resource("dynamodb").Table(os.environ['TABLE_NAME'])
BASE_URL = os.environ.get("BASE_URL", "").rstrip("/")
ALPHABET = string.ascii_letters+string.digits

def respond(status, body):
    return{
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(body)
    }

def valid_url(u):
    p = urlparse(u)
    return p.scheme in ("https", "http") and bool(p.netloc) and len(u)<=2048

def new_code(n=7):
    return "".join(secrets.choice(ALPHABET) for _ in range(n)) 

def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")
    except json.JSONDecodeError:
        return respond(400, {"error":"Invalid JSON body"})

    long_url = (body.get("url") or "").strip()

    if not valid_url(long_url):
        logger.warning("Rejected invalid url")
        return respond(400, {"error":"Provide a valid http/https URL"})

    for _ in range(5):
        code = new_code()
        try:
            table.put_item(
                Item={
                    "short_code": code,
                    "long_url": long_url,
                    "created_at": int(time.time()),
                    "click_count": 0
                },
                ConditionExpression = "attribute_not_exists(short_code)"
            )
        except ClientError as e:
            if e.response["Error"]["Code"] != "ConditionalCheckFailedException":
                logger.exception("DynamoDB error")
                return respond(500, {"error": "Internal Server Error"})
            logger.info("Collision on %s, retrying", code)

        logger.info("Created short-code=%s", code)
        return respond(201,{
            "short_code":code,
            "short_url":f"{BASE_URL}/{code}",
            "long_url":long_url
        })

    logger.error("Couldn't generate short code.")
    return respond(500,{"error":"Couldn't generate short code."})