#!/bin/bash

echo "WIRELESS ACCESS POINT DISCOVERY"

echo "1. Wireless Interfaces"
iw dev

echo "2. Wi-Fi Device Status"
nmcli device status

echo "3. Available Access Points"
nmcli device wifi list

echo "4. Wireless Network Details"
iwconfig

echo "5. Network Information"
ip addr show

echo "Discovery Completed"
