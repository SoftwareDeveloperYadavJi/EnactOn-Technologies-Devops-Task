#!/usr/bin/env python3
import os
import shutil
import subprocess
import datetime
from pathlib import Path
import json
import logging

# ============================
# CONFIGURATION
# ============================
PROJECT_DIR = "demo"        # Project folder to backup
BACKUP_DIR = "localbackup"        # Local backup storage
RCLONE_REMOTE = "gdrive:backup"     # rclone remote + folder
DAILY_KEEP = 7
WEEKLY_KEEP = 4
MONTHLY_KEEP = 3
WEBHOOK_URL = "https://example.com/webhook"  # Replace with your webhook
LOG_FILE = "log/backup_script.log"
# ============================

# Setup logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def create_backup():
    """Create a timestamped zip backup of the project folder"""
    today = datetime.datetime.now()
    timestamp = today.strftime("%Y-%m-%d_%H-%M-%S")
    backup_name = f"backup_{timestamp}.zip"
    backup_path = os.path.join(BACKUP_DIR, backup_name)

    Path(BACKUP_DIR).mkdir(parents=True, exist_ok=True)

    logging.info(f"Creating backup: {backup_path}")
    shutil.make_archive(backup_path.replace(".zip", ""), "zip", PROJECT_DIR)

    return backup_path, today


def upload_to_gdrive(backup_path):
    """Upload backup to Google Drive using rclone"""
    try:
        subprocess.run(["rclone", "copy", backup_path, RCLONE_REMOTE, "--log-level", "ERROR"], check=True)
        logging.info(f"Uploaded {backup_path} to Google Drive")
        return True
    except subprocess.CalledProcessError as e:
        logging.error(f"Upload failed: {e}")
        return False


def rotation_strategy():
    """Rotational backup strategy: keep last X daily, weekly, monthly backups"""
    backups = sorted(Path(BACKUP_DIR).glob("backup_*.zip"))

    daily, weekly, monthly = {}, {}, {}

    for b in backups:
        ts = b.stem.replace("backup_", "")
        try:
            dt = datetime.datetime.strptime(ts, "%Y-%m-%d_%H-%M-%S")
        except ValueError:
            continue

        # Daily
        daily[dt.date()] = b

        # Weekly (Sunday only)
        if dt.weekday() == 6:
            weekly[(dt.year, dt.isocalendar()[1])] = b

        # Monthly
        monthly[(dt.year, dt.month)] = b

    keep_files = set(
        list(daily.values())[-DAILY_KEEP:] +
        list(weekly.values())[-WEEKLY_KEEP:] +
        list(monthly.values())[-MONTHLY_KEEP:]
    )

    for b in backups:
        if b not in keep_files:
            logging.info(f"Deleting old backup: {b}")
            b.unlink()


def send_notification(success, backup_path):
    """Send cURL notification after backup"""
    msg = {
        "status": "success" if success else "failed",
        "file": str(backup_path),
        "timestamp": datetime.datetime.now().isoformat()
    }
    try:
        subprocess.run(
            [
                "curl", "-s", "-X", "POST", WEBHOOK_URL,
                "-H", "Content-Type: application/json",
                "-d", json.dumps(msg)
            ],
            check=True
        )
        logging.info("Notification sent")
    except subprocess.CalledProcessError as e:
        logging.error(f"Failed to send notification: {e}")


def main():
    backup_path, today = create_backup()
    success = upload_to_gdrive(backup_path)

    if success:
        rotation_strategy()

    send_notification(success, backup_path)


if __name__ == "__main__":
    main()
