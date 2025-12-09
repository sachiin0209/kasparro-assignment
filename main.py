from flask import Flask

from api.routes import bp as api_bp
from core.init_db import init_db
from services.etl_runner import start_scheduler

app = Flask(__name__)
app.register_blueprint(api_bp)

# Ensure DB tables exist before anything else
init_db()

# Start periodic ETL in background
start_scheduler()


if __name__ == "__main__":
    # Docker will run this entrypoint
    app.run(host="0.0.0.0", port=8000)
