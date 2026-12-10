import re


def extract_chords(file_path: str) -> set[str]:
    """
    Extracts unique chords from a song file.

    Args:
        file_path (str): Path to the song file containing lyrics and chords.

    Returns:
        set[str]: A set of unique chords.
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()

    pattern = r'\b[A-G][#b]?(?:m|7)?\b'

    return set(re.findall(pattern, text))