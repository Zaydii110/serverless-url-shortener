import os, logging, boto3, json
from botocore.exceptions import ClientError

logger = logging.getLogger()
logger.setLevel(logging.INFO)

table = boto3.resource("dynamodb").Table(os.environ["TABLE_NAME"])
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
    try:
        
        response = table.update_item(
            Key={"short_code":code},
            UpdateExpression="ADD click_count :inc",
            ConditionExpression="attribute_exists(short_code)",
            ExpressionAttributeValues = {
                ":inc":1
            },
            ReturnValues="ALL_NEW"
        )
    except ClientError as e:
        if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
            logger.info("Short link %s not found.", code)
            return respond(404, {"error":"Short link not found."})
        logger.exception("DynamoDB Error")
        return respond(500, {"error":"Internal Server Error."})
    long_url = response["Attributes"]["long_url"]
    logger.info("Redirecting short code = %s", code)
    return {
        "statusCode":302,
        "headers":{
            "Location":long_url
        },
        "body":""
    }