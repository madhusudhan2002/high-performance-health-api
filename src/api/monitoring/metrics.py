from prometheus_client import Counter, Histogram
from prometheus_client import make_asgi_app

REQUEST_COUNT = Counter(
    "request_count",
    "Total Request Count"
)

REQUEST_LATENCY = Histogram(
    "request_latency_seconds",
    "Request latency"
)


def setup_metrics(app):
    metrics_app = make_asgi_app()
    app.mount("/metrics", metrics_app)