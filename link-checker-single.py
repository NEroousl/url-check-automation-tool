import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# 1. වෙබ් අඩවියේ URL එක
target_url = "https://lib.ou.ac.lk/oer-education"

print(f"පරීක්ෂා කරමින් පවතී: {target_url}...")

try:
    # පිටුවේ දත්ත ලබා ගැනීම
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(target_url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    # 2. සියලුම ලින්ක්ස් (<a> tags) සොයා ගැනීම
    # DataTable එකේ තියෙන ලින්ක්ස් වලට විශේෂ class එකක් තියෙනවා නම් soup.find_all('a', class_='...') ලෙස දිය හැක.
    links = soup.find_all('a', href=True)
    
    results = []

    print(f"මුළු ලින්ක්ස් ප්‍රමාණය: {len(links)}")

    for link in links:
        href = link['href']
        link_text = link.text.strip() or "No Text"
        
        # Relative links (e.g. /home) සම්පූර්ණ URL එකක් බවට පත් කිරීම
        if href.startswith('/'):
            href = "https://lib.ou.ac.lk" + href
        
        # අනවශ්‍ය ලින්ක්ස් (javascript, tel, mailto) අත්හැරීම
        if not href.startswith('http'):
            continue

        print(f"Checking: {href}")
        
        try:
            # ලින්ක් එක වැඩදැයි පරීක්ෂා කිරීම (Timeout තත්පර 10ක්)
            check = requests.get(href, headers=headers, timeout=10, allow_redirects=True)
            status = check.status_code
            is_working = "Working" if status == 200 else "Broken"
        except Exception as e:
            status = "Error/Timeout"
            is_working = "Broken"

        results.append({
            "Link Name": link_text,
            "URL": href,
            "Status Code": status,
            "Result": is_working
        })
        
        # Server එකට බරක් නොවීමට තත්පර බාගයක විවේකයක් (Optional)
        time.sleep(0.5)

    # 3. දත්ත ටික Excel එකකට හැරවීම
    df = pd.DataFrame(results)
    file_name = "OER_Link_Report.xlsx"
    df.to_excel(file_name, index=False)

    print(f"\nසාර්ථකයි! '{file_name}' නමින් Excel ගොනුව සකස් කරන ලදී.")

except Exception as main_error:
    print(f"වැරැද්දක් සිදුවිය: {main_error}")