import os, logging, boto3, json
from botocore.exceptions import ClientError

logger = logging.getLogger()
logger.setLevel(logging.INFO)

table = boto3.resource("dynamodb").TABLE(os.environ["TABLE_NAME"])
def respond(status, body):
    return{
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(body)
    }

def lambda_handler(event, context):

    code = (event.get("pathParameters") or {}).get("code") or ""

    if not code:
        return respond(400, {"error":"Missing short code"})

    try:
        response = table.get_item(
            Key={"short_code":code}
        )
        item = response.get("Item")

        if not item:
            return respond(404, {"error":"Short URL not found"})

        long_url = item["long_url"]

        table.update_item(
            Key={"short_code":code},
            UpdateExpression="ADD click_count :inc",
            ExpressionAttributeValue = {
                ":inc":1
            }
        )

        logger.info("Redirect code = %s", code)
        return {
            "statusCode":302,
            "headers":{
                "Location":long_url,
                "Cache-control":"no-cache"
            },
            "body":""
        }
    except ClientError:
        logger.exception("DynamoDB Error")
        return respond(500, {"error":"Internal Server Error"})