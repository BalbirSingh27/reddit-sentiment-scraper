"""
Project Goal:
Scrape posts from the last 30 days on a given keyword (e.g., 'mental health', 'AI automation')
and analyze engagement and sentiment.

Deliverables:
• Scrape 100+ posts
• Save data in CSV/JSON format
• Perform sentiment analysis (VADER/TextBlob)
• Provide keyword & engagement summary

Suggested Stack:
• Language: Python
• Data Collection: BeautifulSoup / SNScrape / PRAW
• Sentiment Analysis: VADER / TextBlob
• Visualization: Streamlit / Matplotlib

Tools Used in This Project:
• Python + PRAW (Reddit API)
• VADER Sentiment Analyzer
• Matplotlib for visualization
• Pandas for data handling
• WordCloud for keyword visualization (bonus dashboard)

Author: Balbir Singh
MS in Business Analytics, Arizona State University
"""

# -------------------- Step 1. Import libraries --------------------
import time
from datetime import datetime
import re

import praw
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt
from wordcloud import WordCloud  # bonus requirement: word cloud

# -------------------- Step 1.1 Helper: simple text cleaner --------------------
def clean_text(text):
    """
    Remove URLs and weird punctuation so the word cloud looks nicer.
    """
    text = re.sub(r"http\S+", "", text)           # drop links
    text = re.sub(r"[^A-Za-z0-9\s]", " ", text)   # keep only letters/numbers/space
    text = re.sub(r"\s+", " ", text)              # collapse extra spaces
    return text.strip()


# -------------------- Step 2. Reddit API Setup --------------------
# Credentials from https://www.reddit.com/prefs/apps  (app type = "script")
reddit = praw.Reddit(
    client_id="O9jQcKsdoDQMB_VM9W7s_A",
    client_secret="dk3ysOZFiJnCrGqFS1Tg97KC3_MR2w",
    user_agent="social-scraper by u/biir_27"
)

# -------------------- Step 3. Topic & Source Configuration --------------------
# You can change KEYWORD to analyze any topic (ex: "mental health", "AI automation")
KEYWORD = "AI AUTOMATION"

# Multiple AI-related subreddits to help us get 100+ relevant recent posts
SUBREDDITS = "technology+ArtificialIntelligence+MachineLearning+OpenAI+Futurology"

LOOKBACK_DAYS = 30          # only keep recent discussion
POST_LIMIT = 300            # ask Reddit for up to 300 recent posts about the keyword

subreddit = reddit.subreddit(SUBREDDITS)
analyzer = SentimentIntensityAnalyzer()
posts = []

print(f"Scraping posts about '{KEYWORD}' from {SUBREDDITS} (last {LOOKBACK_DAYS} days)...")

# cutoff timestamp (now - 30 days)
cutoff_unix = time.time() - (LOOKBACK_DAYS * 24 * 60 * 60)

# -------------------- Step 4. Scrape Reddit data --------------------
# subreddit.search(keyword, sort="new"):
#   - focuses only on posts that mention our keyword
#   - returns newest first
for post in subreddit.search(KEYWORD, sort="new", limit=POST_LIMIT):
    # Keep only posts from last LOOKBACK_DAYS days
    if post.created_utc < cutoff_unix:
        continue

    sentiment_scores = analyzer.polarity_scores(post.title)

    posts.append({
        "Keyword": KEYWORD,
        "Subreddit": post.subreddit.display_name,
        "Title": post.title,
        "Score": post.score,                 # upvotes = engagement signal
        "Comments": post.num_comments,       # comment count = engagement signal
        "Sentiment": sentiment_scores["compound"],  # -1 (neg) to +1 (pos)
        "Created_UTC": post.created_utc,
        "Created_DT": datetime.fromtimestamp(post.created_utc).strftime("%Y-%m-%d %H:%M:%S"),
        "URL": f"https://reddit.com{post.permalink}"
    })

print(f"Collected {len(posts)} recent posts about '{KEYWORD}' in the last {LOOKBACK_DAYS} days.")

# -------------------- Step 5. Save results to CSV --------------------
df = pd.DataFrame(posts)
df.to_csv("Data/reddit_posts.csv", index=False)
print("💾 Data saved to Data/reddit_posts.csv")

if df.empty:
    print("⚠ No posts matched filters, nothing to analyze/plot.")
    raise SystemExit()

# -------------------- Step 6. Sentiment distribution (histogram) --------------------
plt.figure(figsize=(8,5))
plt.hist(df["Sentiment"], bins=20, color="skyblue", edgecolor="black")
plt.title(f"Reddit Sentiment for '{KEYWORD}' (Last {LOOKBACK_DAYS} Days)", fontsize=13)
plt.xlabel("Sentiment Score (-1 = Negative, +1 = Positive)")
plt.ylabel("Number of Posts")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
print("Sentiment histogram displayed.")

# -------------------- Step 7. Engagement & Sentiment Summary --------------------
avg_sentiment = df["Sentiment"].mean()

positive_posts = df[df["Sentiment"] > 0.2]
negative_posts = df[df["Sentiment"] < -0.2]
neutral_posts  = df[(df["Sentiment"] >= -0.2) & (df["Sentiment"] <= 0.2)]

print("\n----- SUMMARY REPORT -----")
print(f"Total posts analyzed: {len(df)}")
print(f"Average sentiment score: {avg_sentiment:.3f}")
print(f"Positive posts: {len(positive_posts)}")
print(f"Neutral posts:  {len(neutral_posts)}")
print(f"Negative posts: {len(negative_posts)}")

# Top 3 high-engagement posts (most commented)
top_engagement = df.sort_values(by="Comments", ascending=False).head(3)

print("\nTop high-engagement posts (by comments):")
for _, row in top_engagement.iterrows():
    print(f"- [{row['Subreddit']}] {row['Title']}")
    print(f"  💬 {row['Comments']} comments | {row['Score']} upvotes")
    print(f"  Link: {row['URL']}")
    print()

# Most positive post
if not positive_posts.empty:
    top_pos = positive_posts.sort_values(by="Sentiment", ascending=False).iloc[0]
    print("Most positive post:")
    print(f"  {top_pos['Title']} (Sentiment={top_pos['Sentiment']:.3f})")
    print(f"  Link: {top_pos['URL']}\n")

# Most negative post
if not negative_posts.empty:
    top_neg = negative_posts.sort_values(by="Sentiment", ascending=True).iloc[0]
    print("Most negative post:")
    print(f"  {top_neg['Title']} (Sentiment={top_neg['Sentiment']:.3f})")
    print(f"  Link: {top_neg['URL']}\n")

print("--------------------------\n")

# -------------------- BONUS A. Sentiment Trend Over Time --------------------
# This satisfies "Bonus: sentiment trend" in the assignment.
df["Created_DT"] = pd.to_datetime(df["Created_DT"])

daily_sentiment = (
    df.groupby(df["Created_DT"].dt.date)["Sentiment"]
      .mean()
      .reset_index()
      .rename(columns={"Created_DT": "Date", "Sentiment": "AvgSentiment"})
)

plt.figure(figsize=(8,4))
plt.plot(daily_sentiment["Date"], daily_sentiment["AvgSentiment"], marker="o")
plt.xticks(rotation=45, ha="right")
plt.title(f"Average Daily Sentiment for '{KEYWORD}' (Last {LOOKBACK_DAYS} Days)")
plt.xlabel("Date")
plt.ylabel("Avg Sentiment (-1 to +1)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
print("Sentiment trend chart displayed.")

# -------------------- BONUS B. Word Cloud --------------------
# This satisfies "Bonus: word cloud" in the assignment.

# join all post titles together into one big string
all_titles_text = " ".join(df["Title"].tolist())

# clean it up so the cloud isn't full of urls and punctuation
all_titles_text = clean_text(all_titles_text)

wc = WordCloud(
    width=800,
    height=400,
    background_color="white",
    colormap="viridis"
).generate(all_titles_text)

plt.figure(figsize=(10,5))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.title(f"Most Common Words in '{KEYWORD}' Posts (Last {LOOKBACK_DAYS} Days)")
plt.tight_layout()
plt.show()
print("Word cloud displayed.")

print("✅ Done. CSV exported, summary printed, dashboard visuals shown (histogram + trend + word cloud).")
