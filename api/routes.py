# from flask import Blueprint, jsonify
# from core.db import run_query
# from core.utils import generate_request_id, now_ms

# bp = Blueprint("api", __name__)


# @bp.get("/data")
# def get_data():
#     start = now_ms()

#     # Fetch rows as mappings (dict-like)
#     rows = run_query(
#         "SELECT id, source, text, created_at FROM unified_data ORDER BY id DESC LIMIT 50"
#     ).mappings().all()

#     # Convert RowMapping -> plain dict
#     data = [dict(row) for row in rows]

#     return jsonify({
#         "request_id": generate_request_id(),
#         "api_latency_ms": now_ms() - start,
#         "count": len(data),
#         "data": data,
#     })


# @bp.get("/health")
# def health():
#     try:
#         run_query("SELECT 1;")
#         return {"db": "ok", "status": "running"}
#     except Exception:
#         return {"db": "down", "status": "error"}, 500


# @bp.get("/stats")
# def stats():
#     row = run_query("SELECT COUNT(*) AS total_records FROM unified_data;").mappings().first()
#     total_records = row["total_records"] if row is not None else 0
#     return {"total_records": total_records}




from flask import Blueprint, jsonify, request
from core.db import run_query
from core.utils import generate_request_id, now_ms

bp = Blueprint("api", __name__)


@bp.get("/data")
def get_data():
    start = now_ms()

    # Simple pagination
    try:
        page = int(request.args.get("page", 1))
        page_size = int(request.args.get("page_size", 50))
    except ValueError:
        page, page_size = 1, 50

    if page < 1:
        page = 1
    if page_size < 1 or page_size > 100:
        page_size = 50

    offset = (page - 1) * page_size

    # Optional source filter ?source=csv/rss/gemini_2_5_flash
    source = request.args.get("source")

    if source:
        rows = run_query(
            """
            SELECT id, source, text, created_at
            FROM unified_data
            WHERE source = :source
            ORDER BY id DESC
            LIMIT :limit OFFSET :offset
            """,
            {"source": source, "limit": page_size, "offset": offset},
        ).mappings().all()

        total_row = run_query(
            "SELECT COUNT(*) AS c FROM unified_data WHERE source = :source",
            {"source": source},
        ).mappings().first()
    else:
        rows = run_query(
            """
            SELECT id, source, text, created_at
            FROM unified_data
            ORDER BY id DESC
            LIMIT :limit OFFSET :offset
            """,
            {"limit": page_size, "offset": offset},
        ).mappings().all()

        total_row = run_query(
            "SELECT COUNT(*) AS c FROM unified_data"
        ).mappings().first()

    data = [dict(row) for row in rows]
    total_count = total_row["c"] if total_row else 0

    return jsonify({
        "request_id": generate_request_id(),
        "api_latency_ms": now_ms() - start,
        "page": page,
        "page_size": page_size,
        "count": len(data),
        "total": total_count,
        "data": data,
    })


@bp.get("/health")
def health():
    try:
        run_query("SELECT 1;")
        return {"db": "ok", "status": "running"}
    except Exception:
        return {"db": "down", "status": "error"}, 500


@bp.get("/stats")
def stats():
    row = run_query(
        "SELECT COUNT(*) AS total_records FROM unified_data;"
    ).mappings().first()
    total_records = row["total_records"] if row is not None else 0
    return {"total_records": total_records}
