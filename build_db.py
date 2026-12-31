import sqlite3
import pandas as pd

df = pd.read_csv('data/reviews_2000.csv')

conn = sqlite3.connect('reviews.db')   # creates the file if it doesn't exist
df.to_sql('reviews', conn, if_exists='replace', index=False)

conn.execute('''
CREATE TABLE IF NOT EXISTS ai_results (
    review_id INTEGER PRIMARY KEY,
    sentiment TEXT,
    topic TEXT,
    needs_followup TEXT,
    summary TEXT
)
''')
conn.commit()
conn.close()