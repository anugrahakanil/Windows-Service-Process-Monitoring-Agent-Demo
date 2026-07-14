from modules.rules import (
    SUSPICIOUS_PARENT_CHILD,
    BLACKLIST,
    SUSPICIOUS_PATHS
)


def check_parent_child(parent_name, child_name):

    parent = parent_name.lower()
    child = child_name.lower()

    if parent in SUSPICIOUS_PARENT_CHILD:

        if child in SUSPICIOUS_PARENT_CHILD[parent]:

            return "HIGH", f"{parent_name} launched {child_name}"

    return None, None


def check_process(process):

    name = (process.get("Name") or "").lower()
    path = (process.get("Path") or "").lower()

    # Blacklisted process
    if name in BLACKLIST:

        return "🔴 CRITICAL", "Blacklisted process detected"

    # Running from Temp / Downloads
    for folder in SUSPICIOUS_PATHS:

        if folder in path:

            return "🟠 HIGH", "Running from suspicious directory"

    return "🟢 Safe", "-"