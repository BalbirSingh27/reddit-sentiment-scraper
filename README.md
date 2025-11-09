# Reddit Sentiment & Engagement Analyzer  
**Scraping, NLP, and Visualization of AI Automation Discussions**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![PRAW](https://img.shields.io/badge/API-Reddit%20PRAW-orange)
![VADER](https://img.shields.io/badge/NLP-VADER%20Sentiment-green)
![Pandas](https://img.shields.io/badge/Data-Pandas-yellow)
![Matplotlib](https://img.shields.io/badge/Viz-Matplotlib%20%7C%20WordCloud-purple)

---

# Balbir Singh  
**Data Analyst | Formerly @ AVNET, Pantech Solutions | MSBA @ ASU | Power BI, SQL, R, Python, Excel, AWS, ML, Tableau**  

[LinkedIn](https://www.linkedin.com/in/bsingh27/) | [GitHub](https://github.com/BalbirSingh27) | [Handshake](https://asu.joinhandshake.com/profiles/hcx7fd) | bsingh73@asu.edu | +1(480-942-7765)

> **“Detail-oriented Data Analyst with a sturdy foundation in analytics and business intelligence, recognized for translating complex datasets into actionable insights that inform strategic decisions.”**

---

## Project Overview

This **Python-based data pipeline** scrapes **recent Reddit discussions** (last 30 days) on **"AI Automation"** and delivers:

- **100+ scraped posts** from subreddits like `r/technology`, `r/MachineLearning`, `r/OpenAI`
- **Sentiment analysis** using **VADER** (compound score: -1 to +1)
- **Engagement metrics** (upvotes, comments)
- **Automated visualizations**:
  - Sentiment distribution histogram
  - Daily sentiment trend
  - Word cloud of dominant terms
- **CSV export** + **human-readable summary report**

---

## Key Insights (AI Automation – Last 30 Days)

| Metric | Value |
|-------|-------|
| **Total Posts Analyzed** | 43 |
| **Average Sentiment** | `+0.030` (slightly positive) |
| **Positive Posts** | 8 |
| **Neutral Posts** | 28 |
| **Negative Posts** | 7 |

### Top Engaged Post (400+ comments)
> **"AI is already replacing coworkers at my job"**  
> `r/Futurology` | 1.3K upvotes | [Link](https://reddit.com/r/Futurology/comments/1o9rr11/)

### Most Positive Post
> **"Will the super rich keep us around to feel better about themselves?"**  
> Sentiment: `+0.886`

### Most Negative Post
> **"CA labor unions: OpenAI products pose a threat to society"**  
> Sentiment: `-0.818`

---

## Tech Stack

| Category | Tools |
|--------|-------|
| **Language** | Python 3.12 |
| **Data Collection** | `praw` (Reddit API) |
| **Data Processing** | `pandas`, `datetime`, `re` |
| **Sentiment Analysis** | `vaderSentiment` |
| **Visualization** | `matplotlib`, `wordcloud` |
| **Output** | CSV, PNG plots, terminal report |

---

## Project Structure
SOCIALSCRAPPER/
│
├── scraper.py              # Main script (scraper + analysis + viz)
├── Data/
│   └── reddit_posts.csv    # Auto-generated
├── summary_report.txt      # Human-readable summary
├── requirements.txt        # Dependencies
├── README.md               # This file
└── venv/                   # Local environment
## How to Run Locally

```bash
# 1. Clone repo
git clone https://github.com/yourusername/social-scraper-ai-automation.git
cd social-scraper-ai-automation

# 2. Set up virtual environment
python -m venv venv
venv\Scripts\activate    # Windows
# source venv/bin/activate  # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run scraper
python scraper.py
