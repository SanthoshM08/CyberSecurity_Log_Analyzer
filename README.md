# Cybersecurity Log Analyzer

A Python-based application to analyze system log files by importing CSV logs into a MySQL database. The tool helps detect security events, identify suspicious activities, and visualize trends effectively.

## Features
- **Failed Login Detection:** Identify IP addresses with failed login attempts.
- **Events per Service:** Summarize total events for each service (SSH, HTTP, etc.).
- **Suspicious IPs:** Detect IPs with multiple failed attempts or unusual activity.
- **Peak Attack Hours:** Analyze the hours when most attacks occur.
- **Visualization:** Graphical insights using Matplotlib for easier understanding.

## Tools & Libraries
- **Python** – Application logic
- **MySQL** – Database to store logs
- **Pandas** – For data handling and analysis
- **Matplotlib** – For visualization
- **VS Code** – Development environment

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/SanthoshM08/Cybersecurity-Log-Analyzer.git
