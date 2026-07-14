import psutil
from modules.alert_engine import (
    check_parent_child,
    check_process
)


def get_running_processes():

    processes = []

    pid_lookup = {}

    # First pass: Collect process information
    for process in psutil.process_iter(
        ["pid", "ppid", "name", "exe", "username"]
    ):

        try:

            process_info = {
            "PID": process.info["pid"],
            "PPID": process.info["ppid"],
            "Name": process.info["name"] or "Unknown",
            "Path": process.info["exe"] or "N/A",
            "User": process.info["username"] or "SYSTEM"
}

            processes.append(process_info)

            pid_lookup[process.info["pid"]] = process.info["name"]

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            continue

    # Second pass: Find parent names and detect suspicious relationships
    for process in processes:

        parent_name = pid_lookup.get(process["PPID"], "Unknown")
        process["Parent"] = parent_name

        severity, reason = check_parent_child(
            parent_name,
            process["Name"]
        )

        if severity:

            process["Risk"] = f"🔴 {severity}"
            process["Reason"] = reason

        else:

            risk, reason = check_process(process)
            process["Risk"] = risk
            process["Reason"] = reason
    processes.sort(
    key=lambda x: x["PID"],
    reverse=True
)
    
    return processes