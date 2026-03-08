import json
import os


def _get_allowed_origins():
    raw_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000")
    return [origin.strip() for origin in raw_origins.split(",") if origin.strip()]


def _build_headers(request_headers):
    allowed_origins = _get_allowed_origins()
    request_origin = (request_headers or {}).get("origin") or (request_headers or {}).get("Origin")

    if "*" in allowed_origins:
        allow_origin = "*"
    elif request_origin in allowed_origins:
        allow_origin = request_origin
    else:
        allow_origin = allowed_origins[0]

    return {
        "Access-Control-Allow-Origin": allow_origin,
        "Access-Control-Allow-Headers": "Content-Type",
        "Access-Control-Allow-Methods": "GET, OPTIONS",
        "Content-Type": "application/json",
    }


def handler(event, context):
    headers = _build_headers(event.get("headers"))
    method = (event.get("httpMethod") or "").upper()

    if method == "OPTIONS":
        return {
            "statusCode": 204,
            "headers": headers,
            "body": "",
        }

    if method != "GET":
        return {
            "statusCode": 405,
            "headers": headers,
            "body": json.dumps({"error": "Method not allowed"}),
        }

    return {
        "statusCode": 200,
        "headers": headers,
        "body": json.dumps({"Ping": "Pong"}),
    }
