import sqlite3
import pandas as pd

conn = sqlite3.connect('reviews.db')
df = pd.read_sql_query('''
    SELECT r.review_id, r.age, r.rating, r.department, r.product_type,
           a.sentiment, a.topic, a.needs_followup, a.summary
    FROM reviews r
    JOIN ai_results a ON r.review_id = a.review_id
''', conn)
df['summary'] = df['summary'].str.replace('\n', ' ', regex=False)
df.to_excel('dashboard_data.xlsx', index=False)
print(len(df), 'rows saved')