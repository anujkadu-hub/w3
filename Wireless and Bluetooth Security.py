#!/bin/bash

echo "WIRELESS AND BLUETOOTH INFORMATION"

echo "1. Wireless Interfaces"
iw dev

echo "2. Wireless Status"
rfkill list

echo "3. Bluetooth Status"
bluetoothctl show

echo "4. Bluetooth Devices"
bluetoothctl devices

echo "5. Bluetooth Scan"
bluetoothctl scan on
