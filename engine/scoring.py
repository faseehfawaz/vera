from engine.signals import *

trust_scores = {}
evidence = {}

for business_id in velocity_flags:
    score = 100
    reasons = []

    if velocity_flags[business_id]:
        score -= 25
        reasons.append("Review velocity anomaly")

    if similarity_flags[business_id]:
        score -= 20
        reasons.append("High linguistic similarity")

    if reviewer_flags[business_id]:
        score -= 20
        reasons.append("Reviewer behavior anomaly")

    if mismatch_flags[business_id]:
        score -= 15
        reasons.append("Rating vs complaint mismatch")

    if score < 0:
        score = 0

    trust_scores[business_id] = score
    evidence[business_id] = reasons
