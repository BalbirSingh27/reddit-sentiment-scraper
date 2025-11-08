🤖 Reddit Sentiment Scraper — “AI Automation” Analysis

👤 Author



Balbir Singh

Master of Science in Business Analytics, Arizona State University



🎯 Project Goal



This project scrapes Reddit posts from the last 30 days on a given keyword (for example, “AI automation” or “mental health”) and performs sentiment analysis and engagement tracking.



The program analyzes how people discuss the topic by:



Scraping recent Reddit posts related to the keyword



Performing sentiment analysis (positive, neutral, negative)



Measuring engagement (upvotes, comments)



Visualizing results using a histogram, trend chart, and word cloud



📦 Deliverables Covered



✅ Scrape 100+ recent Reddit posts about the topic

✅ Save collected data into CSV (Data/reddit\_posts.csv)

✅ Perform sentiment analysis using VADER

✅ Generate engagement + sentiment summary (top posts, most positive, most negative)

✅ Visualize:



Sentiment histogram



Sentiment trend by day (bonus)



Word cloud of top terms (bonus)



This matches all the assignment deliverables:



“Scrape 100+ posts/tweets”



“Save data in CSV/JSON”



“Sentiment analysis”



“Keyword/engagement summary”



Bonus: “Dashboard with sentiment trend \& word cloud”



🧰 Tech Stack



Language: Python 3.12



Libraries Used:



praw — Reddit API wrapper (data collection)



pandas — for handling tabular data



vaderSentiment — for sentiment scoring



matplotlib — for sentiment and trend plots



wordcloud — for generating keyword clouds



datetime, time, re — for time filtering and text cleaning



⚙️ How to Run This Project Locally

Step 1 — Open Terminal in Project Folder



Navigate to your SOCIALSCRAPPER folder



Right-click → Open in Terminal

You should see:



C:\\Users\\balbi\\SOCIALSCRAPPER>



Step 2 — Activate Virtual Environment

venv\\Scripts\\activate





Once activated, it should look like this:



(venv) C:\\Users\\balbi\\SOCIALSCRAPPER>



Step 3 — Install Required Libraries

pip install -r requirements.txt



Step 4 — Run the Scraper

python scraper.py





The script will:



Scrape posts from Reddit



Save them to Data/reddit\_posts.csv



Perform sentiment analysis



Display sentiment histogram, trend, and word cloud



Generate a short summary (summary\_report.txt)



Step 5 — Check Outputs



📂 Data/reddit\_posts.csv — collected posts

📄 summary\_report.txt — summary text report

📊 Histogram \& Trend Graphs — sentiment visuals

☁️ Word Cloud — top frequent terms

