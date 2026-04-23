# SCADA Log & Database Verification (Robot Framework)

Automated test suite that verifies consistency between RTU device logs and a SCADA event database.  
Built with **Python** + **Robot Framework** — no external energy/SCADA libraries required.

## Project Structure

| File | Purpose |
|---|---|
| `setup_mikro.py` | Generates test environment: SQLite database (`scada.db`) and log file (`system.log`) |
| `MikroLib.py` | Custom Python library — keywords for log analysis and SQL queries |
| `tests.robot` | Robot Framework test suite — 8 test cases (smoke, integration, negative) |
| `requirements.txt` | Python dependencies |

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Generate test data (database + logs)
python setup_mikro.py

# 3. Run tests
robot tests.robot
```

After running, open `report.html` in a browser to see the test report.

## What It Tests

- **Log analysis** — searches RTU log files for CRITICAL/WARNING patterns
- **Database verification** — queries SQLite for station alarm statuses
- **Cross-referencing** — validates that log entries match database state
- **Negative testing** — confirms proper handling of unknown stations
- **Data integrity** — verifies expected record counts

## Tech Stack

- Python 3 (sqlite3, file I/O)
- Robot Framework
