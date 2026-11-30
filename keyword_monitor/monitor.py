import logging

import schedule

from .config import INTERVAL_MINUTES, WEBSITES
from .crawler import crawl_site
from .reporting import record_run, write_alerts_to_csv

logger = logging.getLogger(__name__)


def run_monitoring():
    logger.info("Running keyword alert monitoring...")
    all_alerts = []
    total_pages = 0
    for url in WEBSITES:
        logger.info(f"Starting crawl on: {url}")
        alerts, pages = crawl_site(url)
        all_alerts.extend(alerts)
        total_pages += pages
    if all_alerts:
        write_alerts_to_csv(all_alerts)
    else:
        logger.info("No alerts found.")
    record_run(total_pages, len(all_alerts))


def safe_run_monitoring():
    try:
        run_monitoring()
    except Exception:
        logger.exception("Monitoring run failed. Retrying at the next interval.")


def schedule_monitoring():
    schedule.every(INTERVAL_MINUTES).minutes.do(safe_run_monitoring)
    logger.info(f"Monitoring scheduled to run every {INTERVAL_MINUTES} minutes.")
