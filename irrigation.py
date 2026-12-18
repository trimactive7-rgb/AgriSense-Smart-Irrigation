
"""
AgriSense - Smart Irrigation Simulator
Version: 1.0
"""

def check_irrigation(soil_moisture, temperature, humidity):

    if not 0 <= soil_moisture <= 100:
        raise ValueError("Soil moisture must be 0-100")

    if soil_moisture < 30:
        pump = "ON (Simulation)"
        recommendation = "Irrigation Required"

    elif soil_moisture <= 60:
        pump = "STANDBY"
        recommendation = "Monitor Soil"

    else:
        pump = "OFF"
        recommendation = "No Irrigation Needed"

    return pump, recommendation


def main():
    print("\n===== AGRISENSE SYSTEM =====")

    try:
        moisture = float(input("Enter soil moisture (%): "))
        temperature = float(input("Enter temperature (C): "))
        humidity = float(input("Enter humidity (%): "))

        pump, recommendation = check_irrigation(
            moisture, temperature, humidity
        )

        print("\n===== RESULTS =====")
        print("Soil Moisture:", moisture, "%")
        print("Temperature:", temperature, "C")
        print("Humidity:", humidity, "%")
        print("Pump Status:", pump)
        print("Recommendation:", recommendation)

    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
