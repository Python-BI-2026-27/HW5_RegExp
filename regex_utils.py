import re
import shutil
from pathlib import Path


def to_salty_language(text: str) -> str:
    translated = []
    for letter in text:
        translated.append(letter)
        if re.fullmatch(r"[аеёиоуыэюя]", letter, flags=re.IGNORECASE):
            translated.append("с" + letter.lower())
    return "".join(translated)


def find_chords(input_file: str) -> set[str]:
    # covers basic chords with optional sharps, flats, m and 7
    pattern = r"[A-G][#b]?m?7?"
    chords = set()
    with open(input_file, encoding="utf-8") as source:
        for line in source:
            for word in line.split():
                if re.fullmatch(pattern, word):
                    chords.add(word)
    return chords


def rename_files(
    dir: str,
    pattern: str,
    new_pattern=None,
    sample_names=None,
    to_replace: bool = False) -> None:
    if sample_names:
        escaped_names = []
        for sample in sorted(sample_names, key=len, reverse=True):
            escaped_names.append(re.escape(sample))
        names = "|".join(escaped_names)
        sample_pattern = rf"(?<![A-Za-z0-9])({names})(?![A-Za-z0-9])"

    for source in list(Path(dir).iterdir()):
        if not source.is_file() or not re.search(pattern, source.name):
            continue

        name = source.name
        if new_pattern is not None:
            name = re.sub(pattern, new_pattern, name)
        if sample_names:
            parts = re.split(sample_pattern, name)
            # re.split puts the captured sample names at odd indexes
            for index in range(1, len(parts), 2):
                parts[index] = sample_names[parts[index]]
            name = "".join(parts)

        target = source.with_name(name)
        if target.exists():
            continue

        if to_replace:
            source.rename(target)
        else:
            shutil.copyfile(source, target)
