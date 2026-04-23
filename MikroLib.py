"""Custom Python library for Robot Framework.

Provides keywords for log file analysis and SQLite database queries,
simulating SCADA/RTU system verification workflows.
"""

import sqlite3


class MikroLib:
    """Library for verifying SCADA system logs and database state."""

    def search_log_for_pattern(self, file_path, pattern):
        """Search a log file for a given text pattern.

        Returns True if the pattern is found in any line, False otherwise.
        """
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if pattern in line:
                    return True
        return False

    def count_log_occurrences(self, file_path, pattern):
        """Count how many lines in the log file contain the given pattern.

        Returns the count as an integer.
        """
        count = 0
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if pattern in line:
                    count += 1
        return count

    def get_log_lines_matching(self, file_path, pattern):
        """Return all log lines that contain the given pattern.

        Returns a list of matching lines (stripped of trailing whitespace).
        """
        matches = []
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if pattern in line:
                    matches.append(line.strip())
        return matches

    def get_station_status_from_db(self, db_path, station_name):
        """Query the events table for a station's status.

        Returns the status string, or 'NOT_FOUND' if the station does not exist.
        """
        conn = sqlite3.connect(db_path)
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT status FROM events WHERE station = ?", (station_name,)
            )
            result = cursor.fetchone()
            return result[0] if result else "NOT_FOUND"
        finally:
            conn.close()

    def get_all_stations_with_status(self, db_path, status):
        """Return a list of station names that have the given status.

        Returns a list of station name strings.
        """
        conn = sqlite3.connect(db_path)
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT station FROM events WHERE status = ?", (status,)
            )
            return [row[0] for row in cursor.fetchall()]
        finally:
            conn.close()

    def get_event_count(self, db_path):
        """Return the total number of events in the database."""
        conn = sqlite3.connect(db_path)
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM events")
            return cursor.fetchone()[0]
        finally:
            conn.close()
