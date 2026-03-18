# 🚀 Python based automated Link Checker & Excel Report Generator

A professional Python automation tool that scans websites, verifies internal and external links, and generates detailed Excel reports. It is ideal for web developers, SEO specialists, and QA engineers who need to quickly identify broken links (for example, 404 pages).

---

## 🌟 Key Features

- **Automated Link Extraction:** Scans any given URL and extracts all anchor (`<a>`) tags.
- **Smart Status Verification:** Checks HTTP status codes (200, 404, 500, and more) for every link.
- **Excel Reporting:** Generates a clean `.xlsx` report with link name, URL, status code, and result.
- **Reusable Workflow:** Includes a multi-site checker that works with any domain.
- **SEO-Friendly Maintenance:** Helps maintain website health by identifying broken links early.

## 🛠️ Tech Stack

- **Language:** Python
- **Libraries:** BeautifulSoup4, Requests, Pandas, Openpyxl
- **Platform:** Windows, macOS, Linux

---

## 📂 Project Structure

- `link-checker-single.py`: Script for checking one predefined target URL (default: OUSL Library OER page).
- `link-checker-multi.py`: Script that prompts the user to enter any target URL.

---

## 🚀 How to Use

### 1. Clone the Repository

```bash
git clone https://github.com/NREOOusl/AI-Link-Automation-Tool.git
cd AI-Link-Automation-Tool
```

### 2. Install Dependencies

Make sure Python 3.11+ is installed, then run:

```bash
pip install requests beautifulsoup4 pandas openpyxl
```

### 3. Run the Tool

To scan a custom website:

```bash
python link-checker-multi.py
```

Enter the URL when prompted (for example: `https://your-website.com`).

You can also run the predefined single-target script:

```bash
python link-checker-single.py
```

### 4. View Results

After the scan completes, an Excel file (for example, `Link_Report_domain_timestamp.xlsx`) is generated in the same folder.

## 🪟 Windows CMD Quick Start

```cmd
git clone https://github.com/NREOOusl/AI-Link-Automation-Tool.git
cd AI-Link-Automation-Tool
py -3.11 -m pip install requests beautifulsoup4 pandas openpyxl
py -3.11 link-checker-multi.py
```

---

## 👤 Author

Pasindu Malinda (NREOOusl)  
Software Engineer & Web Developer  
Founder of Geekhub Development Agency  
Undergraduate at The Open University of Sri Lanka

## 📄 License

This project is open-source and available under the MIT License.