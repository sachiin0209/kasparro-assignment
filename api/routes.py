from flask import Blueprint, request, jsonify
import time
import uuid

from core.db import fetch_all, fetch_one

bp = Blueprint("api", __name__)


@bp.route("/data", methods=["GET"])
def get_data():
    start = time.time()
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("page_size", 50))
    source = request.args.get("source")

    offset = (page - 1) * page_size

    base_query = "SELECT * FROM unified_data"
    params = {}

    if source:
        base_query += " WHERE source = :source"
        params["source"] = source

    base_query += " ORDER BY created_at DESC LIMIT :limit OFFSET :offset"
    params["limit"] = page_size
    params["offset"] = offset

    rows = fetch_all(base_query, params)
    count_row = fetch_one("SELECT COUNT(*) AS total FROM unified_data")
    total = count_row["total"] if count_row else 0

    latency_ms = int((time.time() - start) * 1000)

    return jsonify(
        {
            "request_id": str(uuid.uuid4()),
            "api_latency_ms": latency_ms,
            "page": page,
            "page_size": page_size,
            "total": total,
            "count": len(rows),
            "data": [dict(r) for r in rows],  # convert RowMapping -> dict
        }
    )


@bp.route("/health", methods=["GET"])
def health():
    start = time.time()
    request_id = str(uuid.uuid4())

    db_status = "ok"
    etl_status = "unknown"
    last_run = None
    db_info = None

    # DB connectivity check
    try:
        ping = fetch_one("SELECT NOW() AS db_time")
        if ping and ping["db_time"] is not None:
            db_info = {"db_time": ping["db_time"].isoformat()}
        else:
            db_info = {"db_time": None}
    except Exception as e:
        db_status = "error"
        db_info = {"error": str(e)}

    # ETL last run summary (if table exists)
    try:
        run = fetch_one(
            "SELECT status, started_at, finished_at "
            "FROM etl_runs ORDER BY id DESC LIMIT 1"
        )
        if run:
            etl_status = run["status"]
            last_run = {
                "status": run["status"],
                "started_at": run["started_at"].isoformat()
                if run["started_at"]
                else None,
                "finished_at": run["finished_at"].isoformat()
                if run["finished_at"]
                else None,
            }
    except Exception:
        # leave etl_status as "unknown"
        pass

    latency_ms = int((time.time() - start) * 1000)

    return jsonify(
        {
            "request_id": request_id,
            "api_latency_ms": latency_ms,
            "db": db_status,
            "db_info": db_info,
            "etl_status": etl_status,
            "last_run": last_run,
        }
    )
