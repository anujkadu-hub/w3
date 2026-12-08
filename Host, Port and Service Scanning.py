
TARGET="127.0.0.1"

echo "1. Host Discovery"
nmap -sn "$TARGET"

echo "2. Port Scanning"
nmap "$TARGET"

echo "3. Service Detection"
nmap -sV "$TARGET"

echo "4. Operating System Detection"
sudo nmap -O "$TARGET"

echo "5. Common Port Scan"
nmap -F "$TARGET"

echo "Scanning Completed"
