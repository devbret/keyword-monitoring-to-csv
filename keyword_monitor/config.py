import os

from dotenv import load_dotenv

load_dotenv()


def get_list_env(name):
    raw = os.getenv(name, "")
    items = (item.strip().strip("\"'") for item in raw.split(","))
    return [item for item in items if item]


KEYWORDS = get_list_env("KEYWORDS")
WEBSITES = get_list_env("WEBSITES")
INTERVAL_MINUTES = int(os.getenv("INTERVAL_MINUTES", "60"))
MAX_LINKS = int(os.getenv("MAX_LINKS", "100"))

OUTPUT_DIR = "csv-files"
RUN_LOG = f"{OUTPUT_DIR}/monitoring_runs.csv"
LOG_FILE = "monitoring.log"
