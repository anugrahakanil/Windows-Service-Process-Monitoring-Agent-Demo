import psutil

def get_windows_services():

    services = []

    try:

        for service in psutil.win_service_iter():

            try:

                s = service.as_dict()

                services.append({

                    "Name": s["name"],
                    "DisplayName": s["display_name"],
                    "Status": s["status"],
                    "StartType": s["start_type"]

                })

            except Exception:
                continue

    except Exception:
        pass

    return services