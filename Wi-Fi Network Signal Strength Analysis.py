#!/bin/bash

echo "WI-FI SIGNAL STRENGTH ANALYSIS"

echo "1. Wireless Interface"
iw dev

echo "2. Wi-Fi Connection Details"
iwconfig

echo "3. Signal Strength"
iw dev wlan0 link

echo "4. Available Wi-Fi Networks"
nmcli device wifi list

echo "5. Signal Monitor"
wavemon
