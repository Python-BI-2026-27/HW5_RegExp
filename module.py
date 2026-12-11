import re

def salty(string):
    vowels = r'([уыаоэеёиюяУЫАОЭЕЁИЮЯ])'
    return re.sub(vowels, lambda m: m.group(0) + 'с' + m.group(0).lower(), string)


def extract_chords(file):
    set_chords = set()
    with open(file, 'r') as f:
        song = [m.rstrip('\n') for m in f.readlines()]
        for line in song:
            chords = re.findall('[ABCDEFG][a-z#]?', line)
            for chord in chords:
                set_chords.add(chord)
    return set_chords
