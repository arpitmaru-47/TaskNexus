import time 

from flask import Response, g, request 
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

REQUEST_COUNT = Counter(
    "tasknexus_http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"]
)

REQUEST_DURATION = Histogram(
    "tasknexus_http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "endpoint"]
)

def init_metrics(app):

    @app.before_request
    def start_timer():
        g.start_time = time.perf_counter()

    @app.after_request
    def record_metrics(response):
        if request.path != "/metrics":
            duration = time.perf_counter() - g.start_time

            endpoint = request.endpoint or "unknown"

            REQUEST_COUNT.labels(
                method=request.method,
                endpoint=endpoint,
                status=response.status_code
            ).inc()

            REQUEST_DURATION.labels(
                method=request.method,
                endpoint=endpoint 
            ).observe(duration)

        return response 

    @app.route("/metrics")
    def metrics():
        return Response(
            generate_latest(),
            mimetype=CONTENT_TYPE_LATEST 
        )