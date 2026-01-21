from engine.loader import *
import pandas as pd

velocity_flags = {}
similarity_flags = {}
reviewer_flags = {}
mismatch_flags = {}

for business_id in reviews["business_id"].unique():
    biz_reviews = reviews[reviews["business_id"] == business_id]
    biz_reviews["review_date"] = pd.to_datetime(biz_reviews["review_date"])

    daily_counts = biz_reviews.groupby(biz_reviews["review_date"].dt.date).size()
    avg_daily = daily_counts.mean()
    velocity_flags[business_id] = daily_counts.max() > avg_daily * 5

    texts = biz_reviews["review_text"].str.lower()
    phrase_counts = texts.value_counts()
    similarity_flags[business_id] = phrase_counts.max() > len(texts) * 0.6

    reviewer_counts = biz_reviews.groupby("reviewer_id").size()
    reviewer_flags[business_id] = reviewer_counts.max() > 5

    complaint_row = complaints[complaints["business_id"] == business_id]
    avg_rating = biz_reviews["rating"].mean()
    mismatch_flags[business_id] = avg_rating > 4.6 and complaint_row["complaint_count"].values[0] > 10
