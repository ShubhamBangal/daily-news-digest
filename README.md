# 📰 Daily News Digest Bot

A Python-based desktop application that fetches and displays top news headlines using the NewsAPI.  
The project demonstrates API integration, modular design, and a simple Tkinter GUI.

---

## 🚀 Features
- Fetches latest news by country and category
- Clean, scrollable desktop UI using Tkinter
- Clickable article links (opens in browser)
- Modular backend and UI separation
- Secure API key handling using environment variables

---

## 🛠 Tech Stack
- Python
- Requests
- NewsAPI
- Tkinter

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/your-username/daily-news-digest.git
cd daily-news-digest

### 2. Install dependencies
pip install -r requirements.txt

### 3. Set environment variable
set NEWS_API_KEY=your_api_key_here

### 4. Run the application
python news_gui.py