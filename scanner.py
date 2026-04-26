import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# Detect SQL Injection
def scan_sql_injection(url):
    print("\n[+] Testing SQL Injection...")
    payloads = ["'", "' OR '1'='1", '" OR "1"="1']
    
    for payload in payloads:
        test_url = url + payload
        response = requests.get(test_url)
        
        errors = ["sql", "mysql", "syntax", "error"]
        for error in errors:
            if error in response.text.lower():
                print(f"[!] Possible SQL Injection vulnerability detected at: {test_url}")
                return
    print("[-] No SQL Injection vulnerability found.")


# Detect XSS
def scan_xss(url):
    print("\n[+] Testing XSS...")
    payload = "<script>alert('XSS')</script>"
    
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    forms = soup.find_all("form")
    
    for form in forms:
        action = form.get("action")
        method = form.get("method", "get").lower()
        
        inputs = form.find_all("input")
        data = {}
        
        for input_tag in inputs:
            name = input_tag.get("name")
            if name:
                data[name] = payload
        
        target_url = urljoin(url, action)
        
        if method == "post":
            res = requests.post(target_url, data=data)
        else:
            res = requests.get(target_url, params=data)
        
        if payload in res.text:
            print(f"[!] XSS vulnerability detected at: {target_url}")
            return
    
    print("[-] No XSS vulnerability found.")


# MAIN FUNCTION
def main():
    url = input("Enter target URL (with http/https): ")
    
    scan_sql_injection(url)
    scan_xss(url)


if __name__ == "__main__":
    main()