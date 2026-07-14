"""
Detection Rules
"""

# Suspicious Parent → Child Relationships
SUSPICIOUS_PARENT_CHILD = {
    "explorer.exe": [
    "powershell.exe",
    "cmd.exe"
],

    "winword.exe": [
        "powershell.exe",
        "cmd.exe",
        "wscript.exe",
        "cscript.exe"
    ],

    "excel.exe": [
        "powershell.exe",
        "cmd.exe"
    ],

    "outlook.exe": [
        "powershell.exe",
        "cmd.exe"
    ],

    "chrome.exe": [
        "cmd.exe",
        "powershell.exe"
    ]
}

# Known dangerous tools
BLACKLIST = [

    "mimikatz.exe",

    "procdump.exe",

    "nc.exe",

    "netcat.exe",

    "psexec.exe"

]

# Suspicious folders
SUSPICIOUS_PATHS = [

    "temp",

    "downloads",

    "appdata\\local\\temp"

]