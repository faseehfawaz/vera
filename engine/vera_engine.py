from engine.scoring import *

results = []

for business_id in trust_scores:
    results.append({
        "business_id": business_id,
        "trust_score": trust_scores[business_id],
        "flags": evidence[business_id]
    })
