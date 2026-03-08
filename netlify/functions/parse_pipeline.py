import base64
import json
import os
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from services.dag_validator import is_dag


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
        "Access-Control-Allow-Methods": "OPTIONS, POST",
        "Content-Type": "application/json",
    }


def _read_json_body(event):
    raw_body = event.get("body") or "{}"
    if event.get("isBase64Encoded"):
        raw_body = base64.b64decode(raw_body).decode("utf-8")
    return json.loads(raw_body)


def handler(event, context):
    headers = _build_headers(event.get("headers"))
    method = (event.get("httpMethod") or "").upper()

    if method == "OPTIONS":
        return {
            "statusCode": 204,
            "headers": headers,
            "body": "",
        }

    if method != "POST":
        return {
            "statusCode": 405,
            "headers": headers,
            "body": json.dumps({"error": "Method not allowed"}),
        }

    try:
        payload = _read_json_body(event)
        nodes = payload.get("nodes", [])
        edges = payload.get("edges", [])

        response_body = {
            "num_nodes": len(nodes),
            "num_edges": len(edges),
            "is_dag": is_dag(nodes, edges),
        }

        return {
            "statusCode": 200,
            "headers": headers,
            "body": json.dumps(response_body),
        }
    except Exception as exc:
        return {
            "statusCode": 400,
            "headers": headers,
            "body": json.dumps({"error": str(exc)}),
        }
