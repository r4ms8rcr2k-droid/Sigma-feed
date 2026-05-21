import feedparser
from flask import Flask, render_template
import time
from datetime import datetime, timezone, timedelta

app = Flask(__name__)
article = [
    {"title": "Automaton", "url": "https://automaton-media.com/feed/"},
    {"title": "IGN Japan", "url": "https://jp.ign.com/feed.xml"},
    {"title": "4Gamer", "url": "https://www.4gamer.net/rss/index.xml"},
]

@app.route("/")
def index():
    entries = []
    for url in article:
        feed = feedparser.parse(url["url"])
        site_date = {
       "site": url["title"],
       "articles": []
    }
        for entry in feed.entries[:5]:
         jp_date_str = "日付不明"
         if 'updated' in entry or 'published' in entry:
            time_struct = entry.updated_parsed
            dt_utc = datetime(*time_struct[:6], tzinfo=timezone.utc)
            dt_jst = dt_utc.astimezone(timezone(timedelta(hours=9)))
            jp_date_str = dt_jst.strftime('%Y年%m月%d日%H時%M分')
         site_date["articles"].append({"title": entry.title, "url": entry.link, "summary": entry.summary, "updated": jp_date_str,})
        entries.append(site_date)
    return render_template("index.html", entry=entries)
app.run()