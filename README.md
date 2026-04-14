# Magoo Readability

<p align="center">
  <img src="assets/images/magoo_logo.png" alt="Magoo Readability Logo" width="320">
</p>

<p align="center">
  <strong>Clarity-first readability analysis for modern content.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-00cc66?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Flask-3.1-00cc66?style=for-the-badge&logo=flask&logoColor=white">
  <img src="https://img.shields.io/badge/HTML5-Markup-00cc66?style=for-the-badge&logo=html5&logoColor=white">
  <img src="https://img.shields.io/badge/CSS3-Styling-00cc66?style=for-the-badge&logo=css3&logoColor=white">
  <img src="https://img.shields.io/badge/JavaScript-UI-00cc66?style=for-the-badge&logo=javascript&logoColor=white">
  <img src="https://img.shields.io/badge/License-MIT-00cc66?style=for-the-badge">
</p>

---

## 🚀 Overview

**Magoo Readability** is a lightweight, developer-friendly Flask application built to analyze and improve written content.

It helps writers, marketers, developers, and SEO teams quickly understand:

- How easy content is to read
- What grade level it targets
- Where complexity can be reduced
- How to improve clarity for real users

Unlike heavy NLP tools, this app runs entirely locally using **pure Python scoring**, making it fast, simple, and reliable.

---

## 📸 Application Preview

<p align="center">
  <img src="assets/screenshots/magooreadability_wholeapp.jpg" alt="Magoo Readability Full App" width="100%">
</p>

---

## ✨ Key Features

### 📊 Readability Analysis
- Flesch Reading Ease
- Flesch-Kincaid Grade Level
- Gunning Fog Index
- Coleman-Liau Index
- SMOG Index
- Automated Readability Index (ARI)

### 🧠 Smart Content Insights
- Sentence complexity detection
- Word and syllable breakdown
- Estimated reading time
- Tone / sentiment indicator

### 🧹 Clean Processing
- Accepts **plain text or HTML**
- Automatically strips HTML before scoring
- Displays cleaned content used for analysis

### ⚡ Fast + Lightweight
- No machine learning models
- No external APIs
- No large dependencies

---

## 🧱 Tech Stack

- **Backend:** Python, Flask  
- **Frontend:** HTML5, CSS3, Vanilla JavaScript  
- **Parsing:** BeautifulSoup4  
- **Architecture:** Lightweight, local-first  

---

## ⚙️ Why Magoo Readability?

This project was designed with **performance, simplicity, and usability** in mind.

✔ No PyTorch  
✔ No Transformers  
✔ No API costs  
✔ No heavy installs  

Everything runs locally using efficient Python logic.

This makes it ideal for:

- Local development tools
- SEO workflows
- Content auditing
- Lightweight SaaS prototypes

---

## 🛠 Installation

### Windows (PowerShell)

```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py