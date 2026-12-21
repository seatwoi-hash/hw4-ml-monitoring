"""Экспорт последней рассчитанной метрики. Ctrl+C завершает сервер."""
from pathlib import Path
from time import sleep
import json
from prometheus_client import Gauge, start_http_server, CollectorRegistry

root = Path(__file__).resolve().parent
registry = CollectorRegistry()
metric = Gauge("model_f1_score", "Credit-g F1, positive class good", registry=registry)
def update():
    report = json.loads((root / "metrics.json").read_text())
    mode = (root / "mode.txt").read_text().strip()
    metric.set({"test": 0.5, **report}[mode])

update()
start_http_server(18004, registry=registry)
print("http://localhost:18004/metrics", flush=True)
while True:
    sleep(1)
    try:
        update()
    except (ValueError, KeyError, OSError):
        metric.set(float("nan"))
