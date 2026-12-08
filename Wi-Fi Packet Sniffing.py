#!/bin/bash

echo "WI-FI PACKET ANALYSIS"

echo "1. Wireless Interfaces"
iw dev

echo "2. Network Interfaces"
ip link show

echo "3. Wi-Fi Connection"
nmcli device status

echo "4. Wireshark Version"
wireshark --version

echo "5. Tshark Version"
tshark --version

echo "6. Capture Own Lab Traffic"
sudo tshark -i any -a duration:20 -w wifi_lab.pcapng

echo "Capture Completed"
