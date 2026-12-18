import os
import socket
import time
import logging
from concurrent.futures import ThreadPoolExecutor

import requests
from flask import Flask, jsonify, request

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger("app")

VERSION = "2.0"
HOSTNAME = socket.gethostname()
app = Flask(__name__)


@app.route("/api/message")
def message():
    return jsonify(message="Hello from Python 2.0 version!", application="Kubernetes homework")


@app.route("/api/info")
def info():
    return jsonify(hostname=HOSTNAME, version=VERSION)


@app.route("/api/compute")
def compute():
    seconds = min(float(request.args.get("seconds", 5)), 15)  # max 15 s
    start = time.time()
    count, n = 0, 2
    while time.time() - start < seconds:  # naive prime counting = CPU burn
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            count += 1
        n += 1
    return jsonify(hostname=HOSTNAME, execution_time=round(time.time() - start, 2),
                   calculation="prime numbers", result=count)


@app.route("/health")
def health():
    return "OK", 200


def load_generator():
    url = os.environ["BACKEND_URL"]
    interval = float(os.environ["REQUEST_INTERVAL"])
    duration = os.environ["COMPUTE_DURATION"]
    concurrent = int(os.environ["CONCURRENT_REQUESTS"])
    log.info("Load generator: url=%s interval=%s duration=%s concurrent=%s",
             url, interval, duration, concurrent)

    def one(_):
        try:
            r = requests.get(f"{url}/api/compute", params={"seconds": duration},
                             timeout=float(duration) + 20)
            log.info("OK %s %s", r.status_code, r.json().get("hostname"))
        except Exception as e:
            log.error("ERROR %s", e)

    while True:
        with ThreadPoolExecutor(max_workers=concurrent) as ex:
            list(ex.map(one, range(concurrent)))
        time.sleep(interval)


if __name__ == "__main__":
    if os.getenv("APP_MODE", "server") == "load-generator":
        load_generator()
    else:
        app.run(host="0.0.0.0", port=5000)
