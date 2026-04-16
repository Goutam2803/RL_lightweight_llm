def reward_fn(response):
    score = 0

    # penalize long answers
    if len(response.split()) > 120:
        score -= 2

    # reward bullet points
    if any(x in response for x in ["1.", "2.", "-", "•"]):
        score += 3

    # penalize paragraphs
    if "\n" not in response:
        score -= 2

    # penalize fluff words
    if any(x in response.lower() for x in ["very", "really", "basically"]):
        score -= 1

    return score