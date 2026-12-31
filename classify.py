import json
import sqlite3
import time
from google import genai
from google.genai import types

LAST_ID = 2000        # process reviews 1 to this number (start small!)
RESET = False       # True = delete old AI results first
BATCH_SIZE = 50     # reviews sent in each request
PAUSE = 13          # seconds to wait between requests

client = genai.Client()           # reads your key from GEMINI_API_KEY
MODEL = 'gemini-3.5-flash-lite'        # paste the exact model ID from AI Studio

PROMPT = '''You are analysing customer reviews for an online clothing retailer.
Below are several reviews, one per line, each starting with its review_id.
Reply with ONLY a JSON list containing one object per review, like this:
[
  {
    "review_id": 12,
    "sentiment": "one of: positive, neutral, negative",
    "topic": "one of: fit, quality, price, style, comfort, delivery, other",
    "needs_followup": "one of: yes, no",
    "summary": "one sentence, max 20 words"
  }
]
Rules:
- sentiment is the customer's overall verdict. positive = happy overall, any complaint is minor. negative = unhappy overall (returning it, or says it doesn't work or doesn't suit them). neutral = clear praise and a real problem together, no clear verdict.
- topic is the MAIN thing the review is about. fit = size, length, cut. style = look, colour, pattern, design, flattering. comfort = how it feels to wear. quality = fabric, stitching, durability, defects. price = value or cost. delivery = shipping or packaging. other = anything else.
- If a review covers several topics, choose the one the customer spends the most words on.
- needs_followup is yes only if the customer is upset, got a faulty or wrong item, or asks for help.

Reviews:
REVIEWS_HERE'''

VALID_SENTIMENT = {'positive', 'neutral', 'negative'}
VALID_TOPIC = {'fit', 'quality', 'price', 'style', 'comfort', 'delivery', 'other'}


def classify_batch(batch):
    # batch is a list of (review_id, review_text) pairs
    lines = []
    for review_id, text in batch:
        lines.append(f'{review_id}: ' + text.replace('\n', ' '))

    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPT.replace('REVIEWS_HERE', '\n'.join(lines)),
        config=types.GenerateContentConfig(response_mime_type='application/json'),
    )
    return json.loads(response.text)


conn = sqlite3.connect('reviews.db')

if RESET:
    conn.execute('DELETE FROM ai_results')
    conn.commit()

# Find reviews that don't have an AI result yet
rows = conn.execute('''
    SELECT r.review_id, r.review_text
    FROM reviews r
    LEFT JOIN ai_results a ON r.review_id = a.review_id
    WHERE a.review_id IS NULL AND r.review_id <= ?
    ORDER BY r.review_id
''', (LAST_ID,)).fetchall()

# Work through the reviews 50 at a time
for i in range(0, len(rows), BATCH_SIZE):
    batch = rows[i:i + BATCH_SIZE]
    batch_ids = {review_id for review_id, text in batch}
    try:
        results = classify_batch(batch)
        for r in results:
            if (r['review_id'] in batch_ids
                    and r['sentiment'] in VALID_SENTIMENT
                    and r['topic'] in VALID_TOPIC
                    and r['needs_followup'] in {'yes', 'no'}):
                conn.execute(
                    'INSERT OR REPLACE INTO ai_results VALUES (?, ?, ?, ?, ?)',
                    (r['review_id'], r['sentiment'], r['topic'],
                     r['needs_followup'], r['summary']),
                )
        conn.commit()
        print('Done up to review', batch[-1][0])
    except Exception as error:
        print('Failed batch starting at review', batch[0][0], '-', str(error)[:150])
        if '429' in str(error) or '503' in str(error):
            print('Google is limiting or overloaded. Stop and try again later.')
            break
    time.sleep(PAUSE)

conn.close()