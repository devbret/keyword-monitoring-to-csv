import os
import time
import logging

import schedule

from keyword_monitor.config import KEYWORDS, OUTPUT_DIR, WEBSITES
from keyword_monitor.logging_setup import configure_logging
from keyword_monitor.monitor import safe_run_monitoring, schedule_monitoring

logger = logging.getLogger(__name__)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    configure_logging()

    if not WEBSITES:
        logger.error(
            "No WEBSITES configured. Add them to your .env file (see .env.template)."
        )
        raise SystemExit(1)
    if not KEYWORDS:
        logger.error(
            "No KEYWORDS configured. Add them to your .env file (see .env.template)."
        )
        raise SystemExit(1)

    logger.info("Initial run of the monitoring system.")
    safe_run_monitoring()
    schedule_monitoring()
    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()
