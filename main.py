from flask import Flask
from api.routes import bp
from services.etl_runner import start_scheduler
from core.init_db import init_db
import threading

app = Flask(__name__)
app.register_blueprint(bp)

# Ensure tables exist before ETL starts
init_db()

# Start ETL in background
threading.Thread(target=start_scheduler, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
