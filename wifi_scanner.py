import platform
import subprocess
from collections import Counter


def scan_wifi():
    system = platform.system()

    if system == "Windows":
        return scan_windows()
    elif system == "Linux":
        return scan_linux()
    else:
        return sample_networks()


def normalize_security(security):
    security = security.upper()

    if "WPA3" in security:
        return "WPA3"
    elif "WPA2" in security:
        return "WPA2"
    elif "WPA" in security:
        return "WPA"
    elif "WEP" in security:
        return "WEP"
    elif "OPEN" in security or "NONE" in security:
        return "Open"
    else:
        return "Open"


def scan_windows():
    try:
        result = subprocess.check_output(
            ["netsh", "wlan", "show", "networks", "mode=bssid"],
            encoding="utf-8",
            errors="ignore"
        )

        networks = []
        current_ssid = None
        security = "Open"
        channel = 6

        for line in result.splitlines():
            line = line.strip()

            if line.startswith("SSID"):
                current_ssid = line.split(":", 1)[1].strip()

            elif "Authentication" in line:
                security = normalize_security(line.split(":", 1)[1].strip())

            elif "Channel" in line:
                value = line.split(":", 1)[1].strip()
                if value.isdigit():
                    channel = int(value)

            elif "Signal" in line and current_ssid is not None:
                signal = line.split(":", 1)[1].strip().replace("%", "")

                if signal.isdigit():
                    networks.append({
                        "ssid": current_ssid,
                        "Security_Type": security,
                        "Signal_Strength": int(signal),
                        "Channel": channel,
                        "Frequency_GHz": 2.4 if channel <= 14 else 5.0,
                        "Hidden_Network": 1 if current_ssid == "" else 0
                    })

        return add_duplicate_status(networks)

    except Exception as e:
        print("Windows scan error:", e)
        return sample_networks()


def scan_linux():
    try:
        result = subprocess.check_output(
            ["nmcli", "-t", "-f", "SSID,SECURITY,SIGNAL,CHAN", "dev", "wifi"],
            encoding="utf-8",
            errors="ignore"
        )

        networks = []

        for line in result.splitlines():
            parts = line.split(":")

            if len(parts) >= 4:
                ssid = parts[0].strip()
                security = normalize_security(parts[1].strip())
                signal = parts[2].strip()
                channel = parts[3].strip()

                channel_num = int(channel) if channel.isdigit() else 6

                networks.append({
                    "ssid": ssid,
                    "Security_Type": security,
                    "Signal_Strength": int(signal) if signal.isdigit() else 0,
                    "Channel": channel_num,
                    "Frequency_GHz": 2.4 if channel_num <= 14 else 5.0,
                    "Hidden_Network": 1 if ssid == "" else 0
                })

        return add_duplicate_status(networks)

    except Exception as e:
        print("Linux scan error:", e)
        return sample_networks()


def add_duplicate_status(networks):
    ssid_counts = Counter(n["ssid"] for n in networks)

    for network in networks:
        network["Duplicate_SSID"] = (
            1 if ssid_counts[network["ssid"]] > 1 and network["ssid"] != "" else 0
        )

    return networks


def sample_networks():
    networks = [
        {
            "ssid": "Home_5G",
            "Security_Type": "WPA2",
            "Signal_Strength": 85,
            "Channel": 6,
            "Frequency_GHz": 5.0,
            "Hidden_Network": 0
        },
        {
            "ssid": "Free_Public_WiFi",
            "Security_Type": "Open",
            "Signal_Strength": 90,
            "Channel": 11,
            "Frequency_GHz": 2.4,
            "Hidden_Network": 0
        },
        {
            "ssid": "Cafe_WiFi",
            "Security_Type": "WPA",
            "Signal_Strength": 45,
            "Channel": 3,
            "Frequency_GHz": 2.4,
            "Hidden_Network": 1
        },
        {
            "ssid": "Free_Public_WiFi",
            "Security_Type": "WPA2",
            "Signal_Strength": 40,
            "Channel": 7,
            "Frequency_GHz": 2.4,
            "Hidden_Network": 0
        }
    ]

    return add_duplicate_status(networks)