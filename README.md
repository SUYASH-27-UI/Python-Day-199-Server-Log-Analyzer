# Python-Day-199-Server-Log-Analyzer
# Python Day 199 – Server Log Analyzer

## Description
A Python application that analyzes server log files and generates useful statistics about HTTP requests, status codes, IP addresses, and errors.

## Features
- Reads server log files.
- Extracts IP addresses and HTTP status codes.
- Counts total requests.
- Finds the most active IP addresses.
- Identifies failed requests.
- Generates CSV reports.

## Technologies
- Python
- re
- csv
- collections.Counter

## Files
- `log_analyzer.py`
- `server.log`

## How to Run
```bash
python log_analyzer.py
```

Enter `server.log` when prompted.

## Output
- `summary_report.csv`
- `error_report.csv`

## Learning Outcomes
- Regular expressions
- Log file parsing
- Data analysis
- CSV report generation
- Exception handling
