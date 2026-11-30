
# NetPulse Monitor

A Python-based Network Monitoring System built with Flask and Nmap.

## Features

- Server Health Monitoring
- CPU, RAM, and Disk Usage Monitoring
- Network Traffic Monitoring
- Automatic Dashboard Refresh
- Nmap Port Scanner
- Web-based Monitoring Dashboard

## Tech Stack

- Python
- Flask
- HTML & CSS
- Nmap
- Psutil
- Python-Nmap

## Project Structure

```text
netpulse-monitor/
├── static/
├── templates/
├── app.py
├── scanner.py
├── test_scanner.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone this repository.

```bash
git clone YOUR_REPOSITORY_URL
cd netpulse-monitor
```

2. Create a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

4. Install Nmap on Ubuntu.

```bash
sudo apt install nmap
```

5. Run the application.

```bash
python app.py
```

6. Open your browser.

```text
http://127.0.0.1:5000
```

## Author

NetPulse Monitor - Final Project
Network Programming Course
