import pandas as pd

df = pd.read_csv('data/reviews_raw.csv')

# Keep only the columns we need, with simpler names
df = df[['Age', 'Rating', 'Review Text', 'Department Name', 'Class Name']]
df.columns = ['age', 'rating', 'review_text', 'department', 'product_type']

# Remove rows with missing values and very short reviews
df = df.dropna(subset=['review_text', 'department', 'product_type'])
df = df[df['review_text'].str.len() > 30]

# Pick 2,000 random reviews (random_state=42 makes it repeatable)
df = df.sample(n=2000, random_state=42).reset_index(drop=True)

# Give each review an ID from 1 to 2000
df.insert(0, 'review_id', range(1, len(df) + 1))

df.to_csv('data/reviews_2000.csv', index=False)
print(df.shape)