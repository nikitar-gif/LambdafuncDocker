import json
import csv
import io
import logging

# Configure logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    logger.info("Lambda execution started")

    # Log incoming event
    logger.info(f"Received event: {json.dumps(event)}")

    data = event.get("data", [])

    if not data:
        logger.error("No data provided in event")
        return {
            "statusCode": 400,
            "body": "No data provided"
        }

    logger.info(f"Number of records received: {len(data)}")

    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=data[0].keys())
    writer.writeheader()
    logger.info("CSV header written")

    for index, row in enumerate(data):
        writer.writerow(row)
        logger.debug(f"Written row {index + 1}: {row}")

    csv_result = output.getvalue()
    logger.info("CSV generation completed successfully")

    return {
        "statusCode": 200,
        "csv_output": csv_result
    }
