import argparse
import csv
import sys
import time
from datetime import datetime
from pathlib import Path

import serial


FIELDNAMES = [
    "timestamp",
    "temperature_c",
    "humidity_percent",
    "mq135_raw",
    "mq135_voltage",
    "air_quality_category",
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Log ESP32 environment-monitor readings to CSV."
    )
    parser.add_argument(
        "-p",
        "--port",
        default="COM3",
        help="Serial port connected to the ESP32 (default: COM3)",
    )
    parser.add_argument(
        "-b",
        "--baud",
        type=int,
        default=115200,
        help="Serial baud rate (default: 115200)",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("data/environment_readings.csv"),
        help="Output CSV file",
    )
    return parser.parse_args()


def is_sensor_row(line: str) -> bool:
    parts = line.split(",")
    return len(parts) == 5 and not line.lower().startswith(
        "temperature_c,"
    )


def main() -> int:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)

    try:
        connection = serial.Serial(args.port, args.baud, timeout=2)
        time.sleep(2)
    except serial.SerialException as exc:
        print(f"Could not open serial port {args.port}: {exc}", file=sys.stderr)
        return 1

    print(f"Logging to {args.output}")
    print("Press Ctrl+C to stop.")

    try:
        with args.output.open("a", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
            if csv_file.tell() == 0:
                writer.writeheader()

            while True:
                line = connection.readline().decode(
                    "utf-8", errors="replace"
                ).strip()
                if not is_sensor_row(line):
                    continue

                parts = line.split(",")
                try:
                    row = {
                        "timestamp": datetime.now().isoformat(timespec="seconds"),
                        "temperature_c": float(parts[0]),
                        "humidity_percent": float(parts[1]),
                        "mq135_raw": int(parts[2]),
                        "mq135_voltage": float(parts[3]),
                        "air_quality_category": parts[4].strip(),
                    }
                except ValueError:
                    print(f"Skipped malformed reading: {line}", file=sys.stderr)
                    continue

                writer.writerow(row)
                csv_file.flush()
                print(
                    f"{row['timestamp']}  "
                    f"T={row['temperature_c']:.1f} C  "
                    f"H={row['humidity_percent']:.1f}%  "
                    f"MQ135={row['mq135_raw']}  "
                    f"{row['air_quality_category']}"
                )
    except KeyboardInterrupt:
        print("\nLogging stopped.")
    finally:
        connection.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())