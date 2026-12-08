

TARGET="example.com"

echo "1. WHOIS Information"
whois "$TARGET"

echo "2. DNS Information"
dig "$TARGET"

echo "3. IP Address"
dig +short "$TARGET"

echo "4. Website Headers"
curl -I "https://$TARGET"

echo "5. DNS Records"
dig "$TARGET" MX
dig "$TARGET" NS
dig "$TARGET" TXT

echo "6. Domain Information Completed"
