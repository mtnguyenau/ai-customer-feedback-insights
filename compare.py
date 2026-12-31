import sqlite3
import pandas as pd

conn = sqlite3.connect('reviews.db')
mine = pd.read_csv('my_labels.csv')
ai = pd.read_sql_query('SELECT review_id, sentiment, topic FROM ai_results', conn)

# Tidy up my labels (remove spaces, make lowercase)
mine['my_sentiment'] = mine['my_sentiment'].str.strip().str.lower()
mine['my_topic'] = mine['my_topic'].str.strip().str.lower()

both = mine.merge(ai, on='review_id')

print('Sentiment agreement:', round((both['my_sentiment'] == both['sentiment']).mean() * 100), '%')
print('Topic agreement:', round((both['my_topic'] == both['topic']).mean() * 100), '%')

neg = both[both['my_sentiment'] != 'positive']
print('Topic agreement (non-positive):', round((neg['my_topic'] == neg['topic']).mean() * 100), '%')

# Show where the AI disagreed with me on sentiment
wrong = both[both['my_sentiment'] != both['sentiment']]
print(wrong[['review_text', 'my_sentiment', 'sentiment']].to_string())

print(pd.crosstab(both['my_topic'], both['topic']))