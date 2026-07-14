# 🛡 Windows Service & Process Monitoring Agent (WSMA)

A real-time Windows process and service monitoring application developed using **Python**, **Flask**, and **psutil**. The application monitors active system processes, detects suspicious parent-child process relationships, identifies processes running from suspicious directories, logs security alerts, and automatically generates system reports.

---

## 📌 Features

- ✅ Real-time monitoring of Windows processes
- ✅ Windows services monitoring
- ✅ Displays CPU and Memory usage
- ✅ Parent-Child process relationship detection
- ✅ Suspicious directory detection
- ✅ Risk classification (Safe, High, Critical)
- ✅ Live search for running processes
- ✅ Automatic alert logging
- ✅ Automatic system report generation
- ✅ Responsive dashboard with modern UI
- ✅ Auto refresh with preserved scroll position

---

## 🛠 Technologies Used

- Python 3
- Flask
- psutil
- HTML5
- CSS3
- JavaScript
- Bootstrap Icons

---

## 📂 Project Structure

```
Windows-Service-Monitor/
│
├── app.py
├── requirements.txt
├── README.md
│
├── modules/
│   ├── process_monitor.py
│   ├── service_monitor.py
│   ├── alert_engine.py
│   ├── logger.py
│   ├── report_generator.py
│   └── rules.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── logs/
│   └── alerts.log
│
├── reports/
│   └── system_report.txt
│
└── screenshots/
    ├── 01_Dashboard_Overview.png
    ├── 02_Process_Monitoring.png
    ├── 03_Suspicious_Path_Detection.png
    ├── 04_PowerShell_Detection.png
    ├── 05_CMD_Detection.png
    ├── 06_Report_Generation.png
    └── 07_Alert_Log.png
```

---

## ⚙ Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/Windows-Service-Monitor.git
```

### Navigate to the project

```bash
cd Windows-Service-Monitor
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

Open your browser and visit

```
http://127.0.0.1:5000
```

---

# 🔍 Detection Rules

The application detects suspicious activities based on predefined rules.

### Parent-Child Process Detection

Examples:

- explorer.exe → cmd.exe
- explorer.exe → powershell.exe
- winword.exe → powershell.exe
- excel.exe → cmd.exe
- outlook.exe → powershell.exe

---

### Blacklisted Processes

Example monitored processes:

- mimikatz.exe
- psexec.exe
- procdump.exe
- netcat.exe
- nc.exe

---

### Suspicious Directory Detection

Processes executed from directories such as:

- Temp
- Downloads
- AppData\Local\Temp

are flagged as suspicious.

---

# 📊 Dashboard

The dashboard displays

- Total Running Processes
- Windows Services
- CPU Usage
- Memory Usage
- Recent Alerts
- Running Processes Table
- Risk Level
- Detection Reason

---

# 📄 Automatic Report Generation

The application automatically generates a report after every scan.

Example:

```
Windows Service & Process Monitoring Report

Processes : 237
Services : 296
Alerts : 1

HIGH | cmd.exe | explorer.exe launched cmd.exe
```

---

# 📝 Alert Logging

Detected alerts are stored inside

```
logs/alerts.log
```

Each log contains

- Timestamp
- Risk Level
- Process Name
- Detection Reason

---

# 📷 Screenshots

## Dashboard

![Dashboard](screenshots/01_Dashboard_Overview.png)

---

## Process Monitoring

![Monitoring](screenshots/02_Process_Monitoring.png)

---

## Suspicious Path Detection

![Path Detection](screenshots/03_Suspicious_Path_Detection.png)

---

## PowerShell Detection

![PowerShell Detection](screenshots/04_PowerShell_Detection.png)

---

## CMD Detection

![CMD Detection](screenshots/05_CMD_Detection.png)

---

## Generated Report

![Report](screenshots/06_Report_Generation.png)

---

## Alert Log

![Logs](screenshots/07_Alert_Log.png)

---

# 🚀 Future Enhancements

- Email notifications for alerts
- PDF report generation
- Malware hash verification
- VirusTotal API integration
- User authentication
- Process termination feature
- Machine Learning-based anomaly detection
- Real-time WebSocket monitoring
- Export reports in CSV and PDF formats

---

# 📌 Use Case

This project demonstrates a lightweight Windows Host Monitoring solution capable of monitoring running processes, detecting suspicious behavior using rule-based analysis, logging security events, and generating reports for cybersecurity analysis and educational purposes.

---

# 👩‍💻 Developed By

**Anugraha K Anil**

B.Tech Computer Science & Engineering (Cyber Security)

Cybersecurity Enthusiast | Python Developer | Flask | Windows Monitoring | Threat Detection

---

## ⭐ If you found this project useful, consider giving it a star on GitHub.