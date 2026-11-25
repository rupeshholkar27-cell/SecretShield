
import math
from collections import Counter

def calculate_entropy(text):
    """Calculate Shannon entropy of a string."""

    if not text:
        return 0.0

    counts = Counter(text)
    entropy = 0.0

    for count in counts.values():
        probability = count / len(text)
        entropy -= probability * math.log2(probability)

    return entropy


def is_suspicious(text):
    """Check whether a string looks random."""

    if len(text) < 16:
        return False

    if not text.isalnum():
        return False

    return calculate_entropy(text) >= 3.5
