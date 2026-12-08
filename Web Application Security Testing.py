#!/bin/bash

TARGET="http://127.0.0.1:3000"

echo "WEB APPLICATION SECURITY TESTING"

echo "1. Website Response"
curl -I "$TARGET"

echo "2. Website Headers"
curl -s -D - -o /dev/null "$TARGET"

echo "3. Website Status"
curl -s -o /dev/null -w "%{http_code}\n" "$TARGET"

echo "4. Check Local Web Port"
nmap -p 80,3000,8080 127.0.0.1

echo "Testing Completed"
