# Magoo Readability

<p align="center">
  <img src="static/images/magoo_logo.png" alt="Magoo Readability Logo" width="320">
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

**Magoo Readability** is a lightweight Flask-based readability analysis tool designed to help you write clearer, more effective content.

It provides fast, local insights into:

- Reading difficulty
- Grade level targeting
- Sentence complexity
- Content structure
- Writing clarity

This tool is built for **real-world usability**, not academic overkill.

---

## 📸 Application Preview

<p align="center">
  <img src="assets/screenshots/magooreadability_wholeapp.jpg" alt="Magoo Readability Full App Preview" width="100%">
</p>

---

## ✨ Features

### 📊 Readability Metrics

- Flesch Reading Ease
- Flesch-Kincaid Grade Level
- Gunning Fog Index
- Coleman-Liau Index
- SMOG Index
- Automated Readability Index (ARI)

### 📈 Structural Analysis

- Word count
- Sentence count
- Character count
- Syllable estimation
- Average sentence length
- Average word complexity

### 🧠 Smart Insights

- Estimated reading time
- Sentiment indicator (lightweight)
- Quick writing improvement tips
- Extractive summary generation

### 🧹 Input Flexibility

- Accepts plain text or HTML
- Automatically cleans HTML before analysis
- Displays the cleaned version used for scoring

---

## ⚙️ Why Magoo Readability?

Most readability tools fall into two categories:

- Too simple, with no useful insights
- Too heavy, requiring ML models, APIs, or large installs

Magoo solves both problems.

- Pure Python implementation
- No heavy dependencies
- No external APIs
- Fast local execution

---

## 🧱 Tech Stack

- Python 3.11+
- Flask 3.x
- HTML5 / CSS3
- Vanilla JavaScript
- BeautifulSoup4

---

## 🛠 Installation

### Windows (PowerShell)

```powershell
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py