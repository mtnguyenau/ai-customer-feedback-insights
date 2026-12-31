# AI Customer Feedback Insights

An AI pipeline that classifies 2,000 clothing reviews, checks its own accuracy, and presents the results in a dashboard.

**Live dashboard:** https://public.tableau.com/app/profile/minh.tu.nguyen4588/viz/AICustomerFeedbackInsights_17986188589310/CustomerFeedbackInsights

<img width="1145" height="549" alt="Dashboard screenshot" src="https://github.com/user-attachments/assets/5296aef0-02ed-4e39-9f5e-de3d4bc356e1" />

## What it does
Customer reviews (CSV) -> SQLite database -> Python + Gemini API labels each review (sentiment, topic, follow-up flag, summary) -> accuracy check against my hand labels -> Tableau Public dashboard.

## Key findings
- 2,000 reviews analysed; 432 (22%) negative.
- Fit is about 55% of negative reviews and quality about 33%.
- 67 reviews (about 3%) flagged for follow-up.
- Average star rating rises from about 2.7 (negative) to 3.8 (neutral) to 4.8 (positive), which supports the AI's sentiment labels.

## How accurate is the AI?
I hand-labelled 100 reviews and compared them with the AI's labels.

| Run | Model | Sentiment agreement | Topic agreement |
|---|---|---|---|
| Prompt 1 | Gemini 3.6 Flash | 82% | 56% |
| Prompt 2 | Gemini 3.6 Flash | 84% | 53% |
| Final (all 2,000) | gemini-3.5-flash-lite | 77% | 49% |

Changing the prompt made no clear difference, and the final model scored lower than the first. Topic agreement is low because fit and style often overlap in the same review, so treat topic results as indicative, not exact.

## Limitations
- Only 100 reviews were labelled, and the labels are my own opinions, so these figures show agreement with my labels, not true accuracy.
- The AI chose 'fit' more often than I did, so the fit share of complaints may be overstated.
- The AI struggles with mixed reviews and sarcasm.
- Results can vary slightly between runs.
- I did not measure the accuracy of the follow-up flags.
- A human should review flagged reviews before any action affects a customer.

## Tools
Python, pandas, SQLite, Gemini API, Tableau Public.

## How to run
1. Download the dataset from Kaggle (link below; check its licence) and save it as `data/reviews_raw.csv`. The dataset is not included in this repo.
2. Install the libraries: `pip install pandas google-genai`
3. Set your API key as an environment variable for your terminal session (never put it in code): `export GEMINI_API_KEY='your-key-here'`
4. Run the scripts in this order: `prepare_data.py`, `build_db.py`, `classify.py`, then `export_dashboard.py`.
5. To repeat the accuracy check, run `export_labels.py`, label `my_labels.csv` by hand, then run `compare.py`.

Dataset: Women's E-Commerce Clothing Reviews (Kaggle) - https://www.kaggle.com/datasets/nicapotato/womens-ecommerce-clothing-reviews

## How I used AI
**AI inside the project:** Gemini (gemini-3.5-flash-lite) labels each review with a sentiment, topic, follow-up flag and one-line summary.

**AI to help me build it:** I used Claude as a coding and learning assistant. It helped me plan the project, write and debug the Python and SQL scripts, and interpret my accuracy results. I ran every script myself, fixed the errors that came up (such as API rate limits, server overload errors and a broken CSV import into Tableau), and made the final decisions on the prompt, the model and what results to report.

**What I did myself:** I hand-labelled 100 reviews as a test set, compared them against the AI's labels, built the Tableau dashboard, and wrote the findings and limitations.

**What I learned:** AI output isn't perfectly consistent. Results changed between models and runs, so I measured agreement against my own labels instead of assuming the labels were right. I also learned that topic categories like fit and style overlap, which limits how accurate topic labelling can be.
