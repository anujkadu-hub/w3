
echo "KALI LINUX LAB VERIFICATION"
echo "OS:"; grep PRETTY_NAME /etc/os-release
echo "User:"; whoami
echo "Kernel:"; uname -r
echo "IP Address:"; hostname -I
echo "Internet:"; ping -c 2 8.8.8.8

for tool in nmap whois curl
do
    command -v "$tool" || echo "$tool not installed"
done

echo "Lab Verification Completed"
