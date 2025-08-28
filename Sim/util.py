import csv
import os
import random

def name_generator(min_length=1, max_length=3):
    vowels = ["a", "o", "e", "i", "u", "ae", "io", "ea", "y"]
    consonants = ["r", "s", "n", "l", "m", "d", "k", "t", "v", "g",
                  "b", "f", "z", "j", "p", "c", "w"]
    special_consonants = ["th", "dr", "sh", "kr", "gr", "tr", "kh", "gh", "ph", "zh",
                          "br", "fr", "sk", "ch", "bl", "gl", "cl", "sn", "qu", "fl", "wh"]
    special_vowels = ["ae", "ia", "ie", "io", "ou", "ei", "oa", "ai", "ea", "ao", "ui", "uu"]
    endings = ["ar", "ion", "or", "eth", "iel", "yn", "in", "an", "on", "en",
               "ax", "us", "is", "as", "ir", "al", "ian", "ys"]

    def wandom(factor=1.5):
        return random.random() ** factor

    length = random.randint(min_length, max_length)
    curr_letter = 0
    name = []
    is_vowel = random.random() < 0.35
    rF = 1.5

    while curr_letter < length:
        if is_vowel:
            if random.random() < 0.4 and curr_letter > 0:
                name.append(special_vowels[int(wandom(rF) * len(special_vowels))])
            else:
                name.append(vowels[int(wandom(rF) * len(vowels))])
        else:
            if random.random() < 0.2 and curr_letter > 0:
                name.append(special_consonants[int(wandom(rF) * len(special_consonants))])
            else:
                name.append(consonants[int(wandom(rF) * len(consonants))])
        is_vowel = not is_vowel
        curr_letter += 1

    # Add ending
    if is_vowel:
        name.append(endings[int(wandom(rF) * len(endings))])
    else:
        name.append(consonants[int(wandom(rF) * len(consonants))])

    result = "".join(name)
    return result.capitalize()

# Global variable to cache the similarity data
_similarity_data = None
_interests_list = None

def _load_similarity_data():

    global _similarity_data, _interests_list

    if _similarity_data is not None:
        return

    _similarity_data = {}

    # Get path to the CSV file in the parent directory
    script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_file = os.path.join(script_dir, 'interest_similarities.csv')

    # Load interests list for index-based lookup
    interests_file = os.path.join(script_dir, 'interests_list.txt')
    try:
        with open(interests_file, 'r') as f:
            _interests_list = [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        _interests_list = []


    try:
        with open(csv_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                interest1 = row['Interest1']
                interest2 = row['Interest2']
                similarity = float(row['Similarity'])

                # Store both directions for easy lookup
                _similarity_data[(interest1, interest2)] = similarity
                _similarity_data[(interest2, interest1)] = similarity
    except FileNotFoundError:
        print(f"Warning: Could not find {csv_file}")

def get_interest_similarity(interest1, interest2):

    _load_similarity_data()

    # Convert indices to interest names if needed
    if isinstance(interest1, int):
        if 0 <= interest1 < len(_interests_list):
            interest1 = _interests_list[interest1]
        else:
            return 0.0

    if isinstance(interest2, int):
        if 0 <= interest2 < len(_interests_list):
            interest2 = _interests_list[interest2]
        else:
            return 0.0


    if interest1 == interest2:
        return 1.0


    return _similarity_data.get((interest1, interest2), 0.0)

def get_interest_by_index(index):

    _load_similarity_data()

    if 0 <= index < len(_interests_list):
        return _interests_list[index]
    return None

def get_interest_index(interest_name):

    _load_similarity_data()

    try:
        return _interests_list.index(interest_name)
    except ValueError:
        return -1



