import shutil
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SOURCE_DIR = BASE_DIR / "source"
BACKUP_DIR = BASE_DIR / "backups"
LOG_DIR = BASE_DIR / "logs"

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
destination = BACKUP_DIR / f"backup_{timestamp}"
log_file = LOG_DIR / "backup.log"

try:
    if not SOURCE_DIR.exists():
        raise FileNotFoundError(f"Source folder does not exist: {SOURCE_DIR}")

    BACKUP_DIR.mkdir(exist_ok=True)
    LOG_DIR.mkdir(exist_ok=True)

    shutil.copytree(SOURCE_DIR, destination)

    deleted_count = 0

    for backup in BACKUP_DIR.iterdir():
        if backup.is_dir():
            age_days = (datetime.now() - datetime.fromtimestamp(backup.stat().st_mtime)).days

            if age_days > 7:
                shutil.rmtree(backup)
                deleted_count += 1

    message = f"[{datetime.now()}] Backup created: {destination} | Old backups deleted: {deleted_count}\n"

except Exception as error:
    LOG_DIR.mkdir(exist_ok=True)
    message = f"[{datetime.now()}] Backup failed: {error}\n"

with open(log_file, "a") as file:
    file.write(message)

print(message)
