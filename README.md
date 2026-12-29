# Pico 2 W Honeypot

A fake admin login page running on a Raspberry Pi Pico 2 W with MicroPython. It records each login attempt with the visitor's IP address.

## How to run
1. Install the Pico 2 W MicroPython firmware.
2. Save a secrets.py file on the Pico containing WIFI_NAME and WIFI_PASSWORD.
3. Click Run and visit the address it prints.

## Skills demonstrated
- Flashed MicroPython firmware, matching the build to the wireless Pico 2 W
- Configured the Pico for Wi-Fi and hosted a web page over HTTP
- Captured POST requests from a fake login form, logging source IP and submitted data
- Verified the honeypot and reviewed its saved log
- Removed Wi-Fi credentials before publishing the code
- Added timestamped logging and an LED alert for each login attempt
- Used Nmap to scan my honeypot, analyzed the probes in its logs and fixed a false positive

## Safety
Tested only on my own home network with made-up logins. Not exposed to the internet.
