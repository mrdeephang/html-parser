# HTML Parser

A **minimalist web-based HTML parser** built with Flask and BeautifulSoup.  
Fetch and view the full HTML of any website in your browser — great for web scraping or quick inspection.

---

## Features

- Enter any website URL and fetch its HTML
- Scrollable output box with **Copy HTML** button
- Lightweight, modern, and easy to extend for scraping projects

---

## Folder Structure

```
html_parser/
├── app.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── requirements.txt
└── Procfile
```

---

## Local Setup

### 1. Clone repository

```bash
git clone https://github.com/mrdeephang/html-parser.git
cd html_parser
```

### 2. Create virtual environment

```bash
# Linux / macOS
python3 -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run locally

```bash
python app.py
```

### 5. Open in browser

Navigate to: `http://127.0.0.1:5000`

Enter any website URL and click **Parse HTML**.

---

## License

Copyright © 2025 Deephang Thegim. All rights reserved.

---

## Contributing

Contributions, issues, and feature requests are welcome!

---

## Author

**Deephang Thegim**  
GitHub: [@mrdeephang](https://github.com/mrdeephang)
