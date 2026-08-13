import random
import sys
import time
from typing import Dict, Tuple
from pathlib import Path

STOP_WORD = 'СТОП'


def load_words(filename: str = 'words.txt') -> Dict[str, str]:
    '''
    Загружает пары «слово,перевод» из текстового файла.
    '''
    words = {}
    file_path = Path(__file__).parent / filename
    try:
        with open(file_path, encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 2:
                    word, translation = parts
                    words[word] = translation
    except FileNotFoundError:
        print(
            f'Файл {filename} не найден. Пожалуйста, создайте файл {filename}'
            f'в той же папке, что и этот модуль.'
        )
        exit(1)
    return words


def print_statistics(score: int, total_time: float) -> None:
    '''
    Выводит итоговую статистику игры: количество очков, общее время, среднее время.
    '''
    if score:
        average_time = total_time / score
        avg_txt = f'{average_time:.2f} сек.'
    else:
        avg_txt = '—'
    print(f'Ваш итоговый счет: {score}')
    print(f'Время игры: {total_time:.2f} секунд (среднее время: {avg_txt})')


def ask_and_check(word: str, correct: str) -> Tuple[bool, bool, float]:
    '''
    Спрашивает перевод слова, возвращает правильность, необходимость выхода
    и время ответа.
    '''
    print(f'Ваше слово: {word}')
    start_time = time.time()
    user_answer = input('Ваш перевод: ')
    end_time = time.time()
    if user_answer.strip().upper() == STOP_WORD:
        return True, False, 0.0
    answer_time = end_time - start_time
    is_correct = user_answer.strip().lower() == correct.strip().lower()
    return False, is_correct, answer_time


def start_game(words: Dict[str, str]) -> None:
    '''
    Запускает основной режим игры: пользователь переводит случайные слова.
    '''
    score = 0
    total_time = 0.0
    print('Чтобы закончить, введите СТОП')
    keys = list(words.keys())

    if not keys:
        print("В базе нет слов. Сначала добавьте слова для игры.")
        return

    while keys:
        random_word = random.choice(keys)
        is_stop, is_correct, answer_time = ask_and_check(
            random_word, words[random_word]
        )
        if is_stop:
            break
        total_time += answer_time
        if is_correct:
            print(f'Верно! Время на ответ: {answer_time:.2f} секунд')
            score += 1
        else:
            print(
                f'Неправильно, правильный ответ: {words[random_word]}'
                f'(Время на ответ: {answer_time:.2f} секунд)'
            )
    print('Спасибо за игру!')
    print_statistics(score, total_time)


def train_until_mistake(words: Dict[str, str]) -> None:
    '''
    Запускает режим игры «до первой ошибки»: пользователь переводит слова,
    но игра завершается после первой ошибки или по команде «СТОП».
    '''
    score = 0
    total_time = 0.0
    print('Режим: игра до первой ошибки! Чтобы выйти вручную, введите СТОП')
    word_list = list(words.keys())
    while word_list:
        random_word = random.choice(word_list)
        is_stop, is_correct, answer_time = ask_and_check(
            random_word, words[random_word]
        )
        if is_stop:
            print('Выход из режима по запросу пользователя.')
            break
        total_time += answer_time
        if is_correct:
            score += 1
            print(
                f'Верно! Всего очков: {score} (ответ за {answer_time:.2f} секунд)'
            )
        else:
            print(f'Ошибка! Неверно. Правильный ответ: {words[random_word]}')
            break
    print_statistics(score, total_time)


def add_words(words: Dict[str, str]) -> None:
    '''
    Добавляет новые слова и переводы по запросу пользователя.
    '''
    print('Чтобы закончить, введите СТОП')
    while True:
        word = input('Введите слово: ')
        if word.strip().upper() == STOP_WORD:
            break
        translation = input('Введите перевод: ')
        if translation.strip().upper() == STOP_WORD:
            break
        words[word] = translation


def show_all_words(words: Dict[str, str]) -> None:
    '''
    Показывает на экране все слова и их перевод.
    '''
    print(
        '; '.join(
            f'{word} - {translation}' for word, translation in words.items()
        )
    )


def save_words(words: Dict[str, str], filename: str = 'words.txt') -> None:
    '''
    Сохраняет пары слов и переводов из словаря в текстовый файл.
    '''
    file_path = Path(__file__).parent / filename
    with open(file_path, 'w', encoding='utf-8') as f:
        for word, translation in words.items():
            f.write(f'{word},{translation}\n')
    print(f'Было сохранено {len(words)} слов в файл {filename}.')


def main():
    words = load_words()
    print(f'Было загружено {len(words)} слов из файла words.txt')
    while True:
        menu = '''Меню:
        1. Начать игру
        2. Добавить слова
        3. Тренировка до первой ошибки
        4. Вывод всех слов
        5. Выход
        '''
        print(menu)
        menu_choice = input('Пункт меню: ')
        if menu_choice == '1':
            start_game(words)
        elif menu_choice == '2':
            add_words(words)
        elif menu_choice == '3':
            train_until_mistake(words)
        elif menu_choice == '4':
            show_all_words(words)
        elif menu_choice == '5':
            save_words(words)
            sys.exit()
        else:
            print('Неизвестный пункт меню')


if __name__ == '__main__':
    main()
