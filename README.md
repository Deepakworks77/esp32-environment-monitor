# ESP32 Environment Monitor

An end-to-end project that collects indoor temperature, humidity, and relative
gas readings with an ESP32, logs the measurements to a computer, trains a
machine-learning model, and uses the forecast to trigger an audio-visual alert.

The system samples sensor data every 10 seconds and predicts whether the
air-quality category will be **Good**, **Moderate**, or **Poor** 30 minutes
ahead.

## Features

- ESP32-based sensor data collection
- DHT11 temperature and humidity measurements
- MQ135 relative air-quality readings
- CSV logging over a serial USB connection
- 30-minute air-quality category prediction
- LED and buzzer warnings for poor air-quality readings
- Model training workflow in Jupyter/Google Colab
- Wiring and project diagrams under `docs/`

## System architecture

```text
DHT11 + MQ135
      |
      v
ESP32 sensor firmware
      |
      | 115200 baud serial data
      v
Python serial logging script
      |
      v
CSV dataset
      |
      v
Jupyter/Google Colab model training
      |
      v
Air-quality category forecast
      |
      v
LED and buzzer alert
```

## Hardware

| Component | Purpose |
|---|---|
| ESP32 DevKit | Sensor control and serial communication |
| DHT11 | Temperature and humidity |
| MQ135 | Relative gas/air-quality reading |
| 10 kOhm resistor | Upper leg of the MQ135 voltage divider |
| 20 kOhm resistor | Lower leg of the MQ135 voltage divider |
| LED | Visual air-quality alert |
| 220 Ohm resistor | LED current limiting |
| Buzzer | Audio air-quality alert |
| USB cable | Power and serial logging |

## Wiring

| Component | ESP32 connection |
|---|---|
| DHT11 VCC | 3.3 V |
| DHT11 GND | GND |
| DHT11 data | GPIO 4 |
| MQ135 VCC | VIN (5 V) |
| MQ135 GND | GND |
| MQ135 AO | 10 kOhm series resistor, then GPIO 34 |
| GPIO 34 | 20 kOhm resistor to GND |
| LED | GPIO 2 through a 220 Ohm resistor |
| Buzzer | GPIO 5 |

The MQ135 output can reach 5 V, while the ESP32 ADC input should not exceed
approximately 3.3 V. The two-resistor divider reduces the voltage before it
is measured by GPIO 34.

## Prerequisites

- Arduino IDE with ESP32 board support
- Python 3.8 or newer
- USB data cable
- An internet browser for Google Colab
- Jupyter support if training locally

Install Python dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

## Getting started

1. Complete the wiring above and verify every shared ground connection.
2. Open `firmware/logger.ino` in Arduino IDE.
3. Select the ESP32 board and the correct USB serial port.
4. Upload the firmware and open Serial Monitor at `115200` baud.
5. Warm up the MQ135 sensor for 24-48 hours before collecting baseline data.
6. Update the serial port setting in `scripts/log_serial.py` if needed.
7. Run `python scripts/log_serial.py` to save readings to a CSV file.
8. Collect data over several days, covering normal and poor-air conditions.
9. Open `notebooks/train_model.ipynb` in Jupyter or Google Colab.
10. Upload the collected CSV and run the training/evaluation cells.

## Repository layout

```text
data/                    Collected and sample datasets
docs/                    Wiring diagrams, guide, and result images
firmware/                ESP32 Arduino sketch
notebooks/               Model training notebook
scripts/                 Serial-to-CSV logging utility
LICENSE                  MIT license
requirements.txt         Python dependencies
```

## Results

Replace these placeholders with measured project results after completing data
collection and model evaluation:

- Dataset: `[number]` rows collected over `[number]` days
- Model: `[model name]`
- Test accuracy: `[accuracy]%`
- Majority baseline: `[accuracy]%`
- No-change baseline: `[accuracy]%`
- Evaluation summary: `[state honestly whether the model beat the baselines]`

## Limitations

- MQ135 readings are relative to the installed sensor and room; they are not
  PM2.5 or an official AQI measurement.
- Sensor calibration and categories are specific to the collected environment.
- DHT11 accuracy is limited, typically about +/-2 degrees C and +/-5% relative
  humidity.
- The 24-48 hour warm-up period and a consistently ventilated sensor area
  improve, but do not guarantee, stable readings.
- The project is not a substitute for certified indoor-air-quality equipment.

## Troubleshooting

- **No serial output:** verify the USB cable, selected port, ESP32 board type,
  and 115200 baud setting.
- **Sensor value is unavailable:** check the sensor power, ground, and GPIO
  connections.
- **ESP32 ADC reading is too high or unstable:** verify the divider resistor
  values and ensure GPIO 34 does not receive more than 3.3 V.
- **Python cannot open the serial port:** close Serial Monitor, confirm that no
  other application owns the port, and update the port in the logging script.

## License

This project is licensed under the [MIT License](LICENSE).