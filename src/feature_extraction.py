# URL ko todne ke liye
from urllib.parse import urlparse

def extract_features(url):
    features = []

    # URL length
    features.append(len(url))

    # Kitne dot (.)
    features.append(url.count('.'))

    # HTTPS hai ya nahi
    features.append(1 if url.startswith("https") else 0)

    # @ symbol hai ya nahi
    features.append(1 if '@' in url else 0)

    return features
