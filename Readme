

# 🚀 Automated Backup and Rotation Script

## 📌 Overview

This project provides a **production-ready Python script** that automates the process of:

* Creating timestamped backups of a project folder.
* Uploading backups to **Google Drive** using `rclone`.
* Applying a **rotational backup strategy** (daily, weekly, monthly).
* Deleting old backups automatically based on retention policy.
* Sending a **webhook notification** after each backup run.
* Logging all actions for auditing and monitoring.

This is useful for **DevOps**, **system administrators**, and **developers** who want a reliable, automated backup system.

---

## ⚙️ Features

✅ Backup project folder into timestamped `.zip` archives
✅ Upload to **Google Drive** using `rclone`
✅ Rotational backup strategy:

* Keep last **X daily backups**
* Keep last **X weekly backups** (e.g., Sundays)
* Keep last **X monthly backups**
  ✅ Automatic deletion of old backups
  ✅ Webhook notification via `cURL`
  ✅ Centralized logging for monitoring

---

## 🛠 Prerequisites

* Python **3.8+**
* [rclone](https://rclone.org/downloads/) (configured with Google Drive)
* Linux/Unix system (recommended for cron automation)

Install `rclone`:

```bash
sudo apt update && sudo apt install rclone -y
rclone config
```

Follow the prompts to link Google Drive.

---

## 📂 Project Structure

```
backup-project/
│── backup.py        # Main script
│── README.md        # Documentation
│── requirements.txt # (optional if you add extra Python libs)
│── logs/            # Backup logs (if configured)
│── backups/         # Local backups
```

---

## ⚙️ Configuration

Edit the **configuration section** in `backup.py`:

```python
PROJECT_DIR = "/path/to/your/project"        # Folder to backup
BACKUP_DIR = "/var/backups/myproject"        # Local backup storage
RCLONE_REMOTE = "gdrive:project-backups"     # rclone remote + folder
DAILY_KEEP = 7
WEEKLY_KEEP = 4
MONTHLY_KEEP = 3
WEBHOOK_URL = "https://example.com/webhook"  # Webhook for notifications
LOG_FILE = "/var/log/backup_script.log"      # Log file location
```

---

## ▶️ Usage

Run manually:

```bash
python3 backup.py
```

Automate with **cron** (daily at 2 AM):

```bash
crontab -e
0 2 * * * /usr/bin/python3 /path/to/backup.py >> /var/log/backup_cron.log 2>&1
```

---

## 🔄 Rotational Backup Strategy

* **Daily:** Keep last `DAILY_KEEP` backups.
* **Weekly:** Keep last `WEEKLY_KEEP` Sunday backups.
* **Monthly:** Keep last `MONTHLY_KEEP` monthly backups.
* Old backups beyond retention are **automatically deleted**.

Example (with DAILY\_KEEP=7, WEEKLY\_KEEP=4, MONTHLY\_KEEP=3):

* Last **7 daily backups** kept.
* Last **4 Sundays** kept.
* Last **3 months** kept.
* Anything older gets deleted.

---

## 📡 Notifications

After each backup, a `cURL` request is sent to the configured webhook.
Example payload:

```json
{
  "status": "success",
  "file": "/var/backups/myproject/backup_2025-08-28_02-00-00.zip",
  "timestamp": "2025-08-28T02:00:00"
}
```

---

## 📝 Logging

All actions are logged to the file specified in `LOG_FILE` (default: `/var/log/backup_script.log`).

Example log entry:

```
2025-08-28 02:00:00 - INFO - Creating backup: /var/backups/myproject/backup_2025-08-28_02-00-00.zip
2025-08-28 02:01:00 - INFO - Uploaded backup to Google Drive
2025-08-28 02:01:05 - INFO - Deleting old backup: /var/backups/myproject/backup_2025-08-10.zip
```

---

## 📌 Future Enhancements

* Support for **rotating backups on Google Drive** (not just local).
* Email/SMS alerts in addition to webhook.
* Dockerized version for easy deployment.

---

## 👨‍💻 Author

**Nitin Yadav**
🚀 DevOps | Backend | Cloud 

