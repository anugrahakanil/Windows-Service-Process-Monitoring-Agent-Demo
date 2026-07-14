from flask import Flask, render_template
import psutil

app = Flask(__name__)


@app.route("/")
def home():

    processes = [
        {
            "Name": "powershell.exe",
            "Parent": "explorer.exe",
            "PID": 4256,
            "User": "SYSTEM",
            "Risk": "🔴 HIGH",
            "Reason": "explorer.exe launched powershell.exe"
        },
        {
            "Name": "cmd.exe",
            "Parent": "explorer.exe",
            "PID": 6104,
            "User": "SYSTEM",
            "Risk": "🔴 HIGH",
            "Reason": "explorer.exe launched cmd.exe"
        },
        {
            "Name": "chrome.exe",
            "Parent": "explorer.exe",
            "PID": 5210,
            "User": "User",
            "Risk": "🟢 Safe",
            "Reason": "-"
        },
        {
            "Name": "notepad.exe",
            "Parent": "cmd.exe",
            "PID": 7128,
            "User": "User",
            "Risk": "🟢 Safe",
            "Reason": "-"
        },
        {
            "Name": "Code.exe",
            "Parent": "explorer.exe",
            "PID": 8400,
            "User": "User",
            "Risk": "🟢 Safe",
            "Reason": "-"
        }
    ]

    services = [{}] * 296

    cpu_usage = psutil.cpu_percent(interval=0.2)
    memory_usage = psutil.virtual_memory().percent

    alerts = [
        {
            "process": "powershell.exe",
            "risk": "🔴 HIGH",
            "reason": "explorer.exe launched powershell.exe"
        },
        {
            "process": "cmd.exe",
            "risk": "🔴 HIGH",
            "reason": "explorer.exe launched cmd.exe"
        }
    ]

    return render_template(
        "index.html",
        processes=processes,
        total_processes=247,
        total_services=296,
        alerts=alerts,
        total_alerts=len(alerts),
        cpu_usage=cpu_usage,
        memory_usage=memory_usage
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)