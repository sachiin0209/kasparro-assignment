import uuid
import time

def generate_request_id():
    return str(uuid.uuid4())

def now_ms():
    return int(time.time() * 1000)
