def count_common_chars(phrase: str, sample_set: set) -> int:
    phrase_set = set(phrase.lower())
    return len(phrase_set & sample_set)
def filter_phrases(phrases_str: str, sample_str: str) -> str:
    sample_set = set(sample_str.lower())
    phrases = phrases_str.split("; ")
    suitable_phrases = []
    for phrase in phrases:
        if count_common_chars(phrase, sample_set) <= 3:
            suitable_phrases.append(phrase)
    return " # ".join(suitable_phrases)
if __name__ == "__main__":
    print("Введите строку фраз, разделенных '; ' (точкой с запятой и пробелом):")
    phrases_input = input("Фразы: ")
    print("Введите строку-образец:")
    sample_input = input("Образец: ")
    result = filter_phrases(phrases_input, sample_input)
    print("Результат:")
    print(result)