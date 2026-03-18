import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from urllib.parse import urlparse
from datetime import datetime

def check_website_links():
    # 1. Get URL from user in English
    print("--- AI Link Automation Tool ---")
    target_url = input("Enter the Website URL (e.g., https://example.com): ").strip()
    
    if not target_url.startswith('http'):
        print("Invalid URL! Please include http:// or https://")
        return

    # Extract base domain for relative links
    domain_info = urlparse(target_url)
    base_url = f"{domain_info.scheme}://{domain_info.netloc}"
    
    print(f"\nInitializing Scan for: {target_url}")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(target_url, headers=headers, timeout=15)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Finding all <a> tags
        links = soup.find_all('a', href=True)
        
        print(f"Total Links Found: {len(links)}")
        results = []

        for index, link in enumerate(links, 1):
            href = link['href']
            link_text = link.text.strip() or "No Text"
            
            # Handling relative links
            if href.startswith('/'):
                full_url = base_url + href
            elif not href.startswith('http'):
                continue
            else:
                full_url = href

            print(f"[{index}/{len(links)}] Checking: {full_url}")
            
            try:
                # Using HEAD request for speed
                check = requests.head(full_url, headers=headers, timeout=10, allow_redirects=True)
                
                # If HEAD is not allowed, try GET
                if check.status_code in [403, 405]:
                    check = requests.get(full_url, headers=headers, timeout=10, allow_redirects=True)
                
                status = check.status_code
                is_working = "Working" if status == 200 else "Broken"
            except:
                status = "Error/Timeout"
                is_working = "Broken"

            results.append({
                "Link Name": link_text,
                "URL": full_url,
                "Status Code": status,
                "Result": is_working
            })
            
            # Slight delay to avoid being blocked
            time.sleep(0.3)

        # 3. Generating the Excel file
        df = pd.DataFrame(results)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        site_name = domain_info.netloc.replace('.', '_')
        file_name = f"Link_Report_{site_name}_{timestamp}.xlsx"
        
        df.to_excel(file_name, index=False)
        print(f"\nSuccess! Report saved as: {file_name}")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    check_website_links()