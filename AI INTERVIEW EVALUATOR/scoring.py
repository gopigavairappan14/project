def final_score(confidence, relevance, sentiment):
    sentiment_bonus = 10 if sentiment == "POSITIVE" else 0
    score = (0.4 * confidence) + (0.5 * relevance) + sentiment_bonus
    return round(score, 2)