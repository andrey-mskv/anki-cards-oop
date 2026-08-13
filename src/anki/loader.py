from pathlib import Path


class TextFileLoader:
    def __init__(self, *, file_path="./words.txt"):
        file_path = Path(file_path)

        if file_path.is_dir():
            raise ValueError('Параметр file_path не должен быть директорией.')

        self.file_path = file_path

    def load_words(self) -> dict:
        '''
        Загружает пары «слово,перевод» из текстового файла.
        '''
        words = {}

        try:
            with open(self.file_path, encoding='utf-8') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) == 2:
                        word, translation = parts
                        words[word] = translation
        except FileNotFoundError:
            print(
                f'Файл {self.file_path} не найден. '
                f'Пожалуйста, создайте файл {self.file_path}'
                f'в той же папке, что и этот модуль.'
            )
            return {}
        return words

    def save_words(self, words: dict) -> None:
        '''
        Сохраняет пары слов и переводов из словаря в текстовый файл.
        '''
        if not isinstance(words, dict):
            raise ValueError('Параметр words должен быть словарем.')

        with open(self.file_path, 'w', encoding='utf-8') as f:
            for word, translation in words.items():
                f.write(f'{word},{translation}\n')
        print(f'Было сохранено {len(words)} слов в файл {self.file_path}.')
