import sqlite3
import pandas as pd

conn = sqlite3.connect('reviews.db')
sample = pd.read_sql_query(
    'SELECT review_id, review_text FROM reviews WHERE review_id <= 100', conn)

sample['my_sentiment'] = ''
sample['my_topic'] = ''
sample.to_csv('my_labels.csv', index=False)