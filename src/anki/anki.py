class Anki:
    def __init__(self, *, words=None):
        if words is None:
            self.words = {}
            return

        if not isinstance(words, dict):
            raise ValueError('Параметр words должен быть словарём (dict).')

        self.words = {}

        for key, value in words.items():
            normalized_key = self.normalize_word(key)
            normalized_value = self.normalize_word(value)
            self.words[normalized_key] = normalized_value

    @staticmethod
    def normalize_word(word: str) -> str:
        '''
        Нормализует слово: убирает пробелы
        и приводит к нижнему регистру.
        '''
        if not isinstance(word, str):
            raise ValueError('Параметр word должен быть строкой (str).')

        return word.strip().lower()

    def add_word(self, word: str, translation: str) -> None:
        '''
        Добавляет слово и его перевод в словарь.
        '''
        if not isinstance(word, str) or not isinstance(translation, str):
            raise ValueError(
                'Параметры word и translation должны быть строками (str).'
            )

        normalized_word = self.normalize_word(word)
        normalized_translation = self.normalize_word(translation)

        self.words[normalized_word] = normalized_translation
