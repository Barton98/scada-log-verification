"""Setup script that generates test environment: SQLite database and log files.

Simulates a SCADA-like system with event data and device logs.
"""

import sqlite3
import os


DB_FILE = "scada.db"
LOG_FILE = "system.log"


def create_database():
    """Create SQLite database with sample SCADA event data."""
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE events (
            id INTEGER PRIMARY KEY,
            station TEXT NOT NULL,
            status TEXT NOT NULL
        )
        """
    )

    sample_events = [
        (1, "Station_A", "ALARM"),
        (2, "Station_B", "OK"),
        (3, "Station_C", "WARNING"),
        (4, "Station_D", "OK"),
    ]
    cursor.executemany("INSERT INTO events VALUES (?, ?, ?)", sample_events)

    conn.commit()
    conn.close()
    print(f"Database '{DB_FILE}' created with {len(sample_events)} events.")


def create_log_file():
    """Create a sample log file simulating RTU device output."""
    log_entries = [
        "2023-10-27 12:00:01 INFO - Connection established with RTU gateway",
        "2023-10-27 12:01:30 INFO - Polling cycle started for Station_A",
        "2023-10-27 12:03:45 INFO - Received telemetry from Station_B",
        "2023-10-27 12:05:10 WARNING - Voltage drop detected at Station_A",
        "2023-10-27 12:05:11 CRITICAL - Power failure at Station_A",
        "2023-10-27 12:05:12 INFO - Alarm dispatched to operator console",
        "2023-10-27 12:10:00 INFO - Station_C heartbeat OK",
        "2023-10-27 12:15:00 WARNING - Communication timeout with Station_D",
    ]

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        for entry in log_entries:
            f.write(entry + "\n")

    print(f"Log file '{LOG_FILE}' created with {len(log_entries)} entries.")


if __name__ == "__main__":
    create_database()
    create_log_file()
    print("\nEnvironment ready: scada.db and system.log created.")
