from datetime import datetime


def generate_report(processes, services, alerts):

    filename = "reports/system_report.txt"

    with open(filename, "w", encoding="utf-8") as report:

        report.write("Windows Service & Process Monitoring Report\n")
        report.write("=" * 60 + "\n\n")

        report.write(f"Generated : {datetime.now()}\n")

        report.write(f"Processes : {len(processes)}\n")

        report.write(f"Services : {len(services)}\n")

        report.write(f"Alerts : {len(alerts)}\n\n")

        report.write("===== ALERTS =====\n\n")

        if alerts:

            for alert in alerts:

                report.write(

                    f"{alert['risk']} | "

                    f"{alert['process']} | "

                    f"{alert['reason']}\n"

                )

        else:

            report.write("No suspicious activity detected.\n")

    return filename