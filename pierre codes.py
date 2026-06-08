
from collections import Counter


def text_analyzer(text: str):
    # Filter out spaces and punctuation, convert to lowercase
    clean_text = [char.lower() for char in text if char.isalnum()]
    frequencies = Counter(clean_text)

    print(f'Analyzing: "{text}"\n')
    print(f"{'Letter':<8} | {'Count':<5} | Frequency Graph")
    print("-" * 45)

    # Sort alphabetically by letter
    for letter, count in sorted(frequencies.items()):
        graph = "*" * count
        print(f"{letter:<8} | {count:<5} | {graph}")


sample_phrase = "Python 3.10 match-case is awesome!"
text_analyzer(sample_phrase)