
# Readability Checker

> A fast, lightweight readability analysis tool built for real-world content workflows.

![Python](https://img.shields.io/badge/Python-3.11%2B-00cc66?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-00cc66?style=for-the-badge&logo=flask&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-Markup-00cc66?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Styling-00cc66?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-UI-00cc66?style=for-the-badge&logo=javascript&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-00cc66?style=for-the-badge)

A lightweight, GitHub-ready Flask application for analyzing readability, grade level, sentence complexity, and content clarity from plain text or HTML.

---

## Screenshots

### Main Interface
![Main UI](assets/screenshots/readability_overview.jpg)

### Text Input Example
![Text Input](assets/screenshots/textinput.jpg)

### Analysis Results
![Results](assets/screenshots/metricresults.jpg)

### Summary & Cleaned Text
![Summary](assets/screenshots/summarycleanedtext.jpg)

### Metric Guide & Interpretation
![Metrics](assets/screenshots/metricexplanation.jpg)

---

## Overview

Readability Checker is designed for writers, marketers, developers, SEO teams, and content editors who need quick readability feedback without installing a heavyweight NLP or machine-learning stack.

The app:
- cleans pasted HTML
- scores readability using pure Python formulas
- calculates structural metrics
- estimates reading time
- generates a lightweight extractive summary

All of this runs locally with minimal dependencies.

---

## Highlights

- Analyze plain text or HTML input
- Strip HTML before scoring
- Calculate readability metrics directly in Python
- Review Flesch Reading Ease and Flesch-Kincaid Grade
- View Gunning Fog, Coleman-Liau, SMOG, and ARI scores
- See word, sentence, syllable, character, and read-time counts
- Get fast interpretive guidance for copy simplification
- Generate a lightweight extractive summary with no large-model dependencies
- Clean black + `#00cc66` interface
- Load sample text, clear input, and copy results instantly

---

## Tech Stack

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- BeautifulSoup4

---

## Why this version is lightweight

This rebuild removes heavy NLP dependencies and avoids large model downloads.

- No PyTorch
- No transformers
- No external APIs

All readability scoring is implemented directly in Python, making the app:
- faster to install
- easier to run
- more stable across environments

---

## Installation

### Windows PowerShell

```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open:

```text
http://127.0.0.1:5004
```

### macOS / Linux

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

---

## Project Structure

```text
readability-checker/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── assets/
│   └── screenshots/
├── static/
│   ├── app.js
│   ├── favicon.svg
│   └── style.css
└── templates/
    └── index.html
```

---

## Usage

1. Start the Flask app
2. Paste plain text or HTML into the editor
3. Click **Analyze text**
4. Review:
   - readability scores
   - structural metrics
   - summary
   - writing guidance
5. Copy results as needed

---

## Recommended GitHub / Gitea package contents

Commit only the application files:

- `app.py`
- `requirements.txt`
- `README.md`
- `LICENSE`
- `templates/`
- `static/`
- `assets/`
- `.gitignore`

Do not commit:
- `venv/`
- `__pycache__/`

---

## License

MIT

---

## Author

Built by [Green Tee Design](https://www.greenteedesign.com/)  
Trevor Elliott © 2026
