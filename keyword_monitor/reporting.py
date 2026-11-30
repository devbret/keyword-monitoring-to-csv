import os
import csv
import logging
from datetime import datetime

from .config import OUTPUT_DIR, RUN_LOG, WEBSITES

logger = logging.getLogger(__name__)


def write_alerts_to_csv(alerts):
    filename = (
        f"{OUTPUT_DIR}/keyword_alerts_{datetime.now().strftime('%Y%m%d%H%M%S')}.csv"
    )
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["URL", "Keywords Found", "Timestamp"])
        for alert in alerts:
            writer.writerow(
                [alert["url"], ", ".join(alert["keywords"]), alert["timestamp"]]
            )
    logger.info(f"Alerts written to {filename}")


def record_run(pages_crawled, alerts_found):
    new_file = not os.path.exists(RUN_LOG)
    with open(RUN_LOG, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if new_file:
            writer.writerow(["Timestamp", "Sites", "Pages Crawled", "Alerts Found"])
        writer.writerow(
            [
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                len(WEBSITES),
                pages_crawled,
                alerts_found,
            ]
        )
