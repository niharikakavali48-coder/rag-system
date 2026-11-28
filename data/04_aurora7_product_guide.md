# Aurora-7 Sensor: Product Guide and FAQ

The Aurora-7 is Zephyrine Labs' current flagship environmental sensor, released in October 2025. It replaces the Aurora-5 and is designed for greenhouses, vineyards and cold storage.

## Hardware summary

- **Dimensions:** 84 mm x 52 mm x 21 mm. Weight: 96 grams including batteries.
- **Housing:** Glass-filled polycarbonate rated IP67. Tested to survive 30 minutes under 1 metre of water.
- **Operating temperature:** -30 to +60 degrees Celsius for the sensor; -20 degrees Celsius is the minimum for reliable radio range due to battery chemistry.
- **Sensors:** Air temperature (accuracy plus or minus 0.2 degrees Celsius), relative humidity (plus or minus 1.8 percent), barometric pressure, light intensity in lux, and an optional probe for soil moisture and soil temperature.
- **Battery:** Two replaceable AA lithium cells. The rated battery life is **412 days** at the default reporting interval of 10 minutes. At a 1-minute interval, expect approximately 70 days.
- **Radio:** LoRaWAN in the EU868 and IN865 bands. The typical range is 800 metres in a greenhouse and up to 4 kilometres in open vineyards. A Bluetooth Low Energy radio is used for setup only.
- **Memory:** The sensor stores up to 6,000 readings locally, which is about 41 days at the default interval, so that data is not lost if the gateway goes offline.

## Setting up a sensor

1. Remove the sensor from the box and pull the plastic tab to connect the batteries. The status light blinks white.
2. Open the Meridian mobile app, tap "Add sensor," and hold the phone close to the device. The app pairs over Bluetooth.
3. Name the sensor and assign it to a zone. A zone is a group of sensors, for example "Greenhouse 4 North Row."
4. The sensor performs a self-test. A solid green light means success. Three red blinks mean the self-test failed.
5. Mount the sensor using the included wall bracket or cable-tie loop. Place it at plant height, away from direct sunlight, and at least 30 centimetres from any heating pipe.

## Status light codes

| Light pattern | Meaning |
|---|---|
| Slow white blink | Waiting for setup |
| Solid green (5 s) | Setup successful or button press confirmed |
| Single green blink every 10 min | Normal operation (can be disabled in the app) |
| Three red blinks | Self-test failed |
| Slow amber blink | Battery below 15 percent |
| Fast amber blink | Cannot reach a gateway |
| Alternating red and amber | Firmware update in progress, do not remove batteries |

## Firmware updates

Firmware updates are delivered over the air through the gateway. The sensor downloads the update in small fragments, verifies the cryptographic signature, and installs it only if the battery is above 40 percent. The device keeps a backup copy of the previous firmware and automatically reverts if the new firmware fails to report in within 15 minutes of installation. Firmware updates are rolled out in waves: 1 percent of devices, then 10 percent, then 50 percent, then all devices, with a 24-hour observation window between waves.

## The Meridian dashboard

Meridian is the cloud dashboard that displays the sensors' readings. Key features:

- **Zones and views.** Group sensors into zones and compare zones side by side.
- **Alerts.** Create alerts for conditions such as "humidity above 85 percent for more than 20 minutes." Alerts can be delivered by push notification, email or SMS. SMS alerts cost 0.04 euros each beyond the first 100 per month.
- **Dew-point watch.** A built-in rule that warns when the air temperature approaches the dew point, which helps prevent mould and condensation.
- **Growing degree days.** Meridian automatically calculates growing degree days for each zone, using a configurable base temperature.
- **Data export.** Readings can be exported as CSV or accessed via the REST API. The API allows **600 requests per minute** per customer. Historical data is retained for **5 years** on the Standard plan and for **10 years** on the Pro plan.

### Plans and pricing

- **Standard:** 2.90 euros per sensor per month. Includes dashboards, 5 alert rules per zone and 5 years' data retention.
- **Pro:** 4.60 euros per sensor per month. Adds unlimited alert rules, API access, 10 years' data retention and priority support with a **4-hour** response target.
- **Enterprise:** Custom pricing for deployments of more than 5,000 sensors. Includes a dedicated customer success manager and an uptime guarantee of 99.95 percent.

The Aurora-7 hardware costs 79 euros per unit, with volume discounts of 10 percent for orders above 100 units and 18 percent above 1,000 units.

## Frequently asked questions

**Q: How often does the sensor report?**
A: By default every 10 minutes. You can set the interval anywhere from 1 minute to 60 minutes in the Meridian app. Shorter intervals reduce battery life significantly.

**Q: Can I use the Aurora-7 outdoors?**
A: Yes. It is rated IP67 and works down to -30 degrees Celsius, though radio range reduces below -20. For direct outdoor use we recommend the optional radiation shield (part number AZ-RS-07) so that sunlight does not heat the housing and distort the temperature reading.

**Q: My sensor shows a fast amber blink. What do I do?**
A: The sensor cannot reach a gateway. Check that the gateway is powered and online, then move the sensor closer. Metal walls and dense foliage can reduce range. If the problem persists, restart the sensor by holding the button for 8 seconds.

**Q: How do I reset the sensor to factory settings?**
A: Hold the button for 15 seconds until the light flashes red then white. This erases the pairing and stored readings.

**Q: What does the warranty cover?**
A: The hardware has a **3-year warranty** covering manufacturing defects. The warranty does not cover water ingress when the housing seal has been opened, or damage caused by non-lithium batteries. Batteries are not covered.

**Q: Is the Aurora-7 compatible with older Aurora-5 gateways?**
A: Yes, with a firmware update on the gateway to version 5.4 or later. The Aurora-7 supports all gateways sold since 2022.

**Q: How accurate is the soil moisture probe?**
A: The probe reports volumetric water content to within plus or minus 3 percent after calibration. A calibration routine for each soil type is available in the Meridian app, and takes about 20 minutes.

**Q: Can the data be used for organic certification records?**
A: Yes. Meridian can generate a time-stamped, tamper-evident report of temperature and humidity logs that is accepted by several certification bodies, including Estonia's Maaelu Organic Registry. Always confirm with your own certifier first.
