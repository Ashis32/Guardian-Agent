import logging
import logging.handlers
import random
import time
import json
from datetime import datetime

# ---------- JSON Formatter ----------
class JsonFormatter(logging.Formatter):
    def format(self, record):
        payload = {
            "timestamp": datetime.utcfromtimestamp(record.created).isoformat() + "Z",
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "funcName": record.funcName,
            "line": record.lineno
        }
        if record.exc_info:
            payload["exc_info"] = self.formatException(record.exc_info)
        return json.dumps(payload)

# ---------- Logging Setup ----------
log_file = "app.log"
logger = logging.getLogger("demo_app")
logger.setLevel(logging.DEBUG)

# Rotating file to avoid unlimited growth (5 files, 5MB each)
handler = logging.handlers.RotatingFileHandler(log_file, maxBytes=5*1024*1024, backupCount=5)
handler.setFormatter(JsonFormatter())
logger.addHandler(handler)

# Also print to stdout (helps when running in Docker)
stream_handler = logging.StreamHandler()
stream_handler.setFormatter(JsonFormatter())
logger.addHandler(stream_handler)

# ---------- Demo behavior ----------
ACTIONS = ["compute", "database", "api", "cache", "auth"]

def process_request(request_id):
    action = random.choice(ACTIONS)
    logger.info(f"request_id={request_id} action={action} status=started")

    # Simulate latencies
    time.sleep(random.uniform(0.05, 0.25))

    r = random.random()
    if r < 0.08:
        # Simulated crash / exception
        try:
            raise RuntimeError(f"{action} catastrophic failure (simulated)")
        except Exception:
            logger.exception(f"request_id={request_id} action={action} status=error")
    elif r < 0.25:
        logger.warning(f"request_id={request_id} action={action} status=warning high_latency")
    else:
        logger.info(f"request_id={request_id} action={action} status=success")

def run_loop():
    logger.info("demo_app started")
    request_counter = 0
    while True:
        request_counter += 1
        # Occasionally generate a short burst of errors
        burst = (random.random() < 0.05)
        if burst:
            for _ in range(random.randint(3, 8)):
                process_request(f"burst-{request_counter}-{_}")
        else:
            process_request(f"r-{request_counter}")
        time.sleep(0.8)

if __name__ == "__main__":
    run_loop()
