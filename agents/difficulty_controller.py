def next_difficulty(current, score):
    if score >= 8:
        return "hard"
    elif score >= 5:
        return "medium"
    else:
        return "easy"
