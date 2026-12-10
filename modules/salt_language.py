import re

def salt_language(text: str) -> str:
    """
    Converts Russian text into "salt language".

    Adds the letter 'с' after each vowel and repeats
    the vowel in lowercase.

    Args:
        text (str): The input text in Russian.

    Returns:
        str: The text converted into "salt language".
    """
    pattern = r'[аеёиоуыэюяАЕЁИОУЫЭЮЯ]'

    def replace_vowel(match: re.Match) -> str:
        vowel = match.group(0)
        return vowel + 'с' + vowel.lower()

    return re.sub(pattern, replace_vowel, text)