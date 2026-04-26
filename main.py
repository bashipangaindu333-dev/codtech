from port_scanner import scan_ports
from password_audit import run_password_audit

def main():
    print("=== Penetration Testing Toolkit ===")
    print("1. Port Scanner")
    print("2. Password Strength Checker")
    
    choice = input("Choose option: ")
    
    if choice == "1":
        target = input("Enter target IP: ")
        ports = [21, 22, 23, 80, 443]
        scan_ports(target, ports)
    
    elif choice == "2":
        run_password_audit()
    
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()