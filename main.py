"""1: Основы потоков
Создайте программу, которая запускает два потока. Один поток
должен выводить числа от 1 до 50 с интервалом в 0.5 секунды, а
другой поток – буквы от A до Z с аналогичным интервалом.
"""
# import threading
# import time
#
# def print_numbers():
#     for i in range(1, 51):
#         print(f"Число: {i}")
#         time.sleep(0.5)
#
# def print_letters():
#     for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
#         print(f"Буква: {letter}")
#         time.sleep(0.5)
#
# thread1 = threading.Thread(target=print_numbers)
# thread2 = threading.Thread(target=print_letters)
#
# thread1.start()
# thread2.start()
#
# thread1.join()
# thread2.join()
#
# print("Все потоки завершены!")


"""
2: Сумма массивов
Напишите программу, которая делит массив из 1000 случайных чисел 
на 4 части и считает сумму каждой части в отдельном потоке. Затем 
основной поток должен выводить общий результат.
"""
# import threading
# import random
#
# def sum_array_part(arr, start, end, result, index):
#     result[index] = sum(arr[start:end])
#
# arr = [random.randint(1, 100) for _ in range(1000)]
# result = [0] * 4
# threads = []
# part_size = len(arr) // 4
#
# for i in range(4):
#     start = i * part_size
#     end = start + part_size if i < 3 else len(arr)
#     thread = threading.Thread(
#         target=sum_array_part,
#         args=(arr, start, end, result, i)
#     )
#     threads.append(thread)
#     thread.start()
#
# for thread in threads:
#     thread.join()
#
# total = sum(result)
# print(f"Частичные суммы: {result}")
# print(f"Общая сумма: {total}")

"""
3: Выполнение задач в несколько потоков
Создайте программу, где используется несколько потоков для выполнения 
различных математических операций (например, сложение, вычитание, умножение, 
деление) над одним и тем же набором чисел. Результаты каждой операции должны выводиться в консоль.
"""
# import threading
#
# def add(a, b):
#     print(f"{a} + {b} = {a + b}")
#
# def subtract(a, b):
#     print(f"{a} - {b} = {a - b}")
#
# def multiply(a, b):
#     print(f"{a} * {b} = {a * b}")
#
# def divide(a, b):
#     if b != 0:
#         print(f"{a} / {b} = {a / b}")
#     else:
#         print("Деление на ноль!")
#
# a, b = 22, 4
# threads = [
#     threading.Thread(target=add, args=(a, b)),
#     threading.Thread(target=subtract, args=(a, b)),
#     threading.Thread(target=multiply, args=(a, b)),
#     threading.Thread(target=divide, args=(a, b))
# ]
#
# for thread in threads:
#     thread.start()
#
# for thread in threads:
#     thread.join()
"""
4: Ограничение потока
Напишите программу, имитирующую систему, которая ограничивает количество 
одновременно запущенных потоков. Например, если у вас есть 10 задач, и вы хотите, 
чтобы одновременно выполнялось только 3 потока, используйте ThreadPoolExecutor для управления количеством потоков.
"""
# from concurrent.futures import ThreadPoolExecutor
# import time
#
# def task(n):
#     print(f"Задача {n} начата")
#     time.sleep(2)
#     print(f"Задача {n} завершена")
#
# with ThreadPoolExecutor(max_workers=3) as executor:
#     for i in range(10):
#         executor.submit(task, i)
"""
5: Многопоточный веб-скрейпинг
Создайте простой скрипт для веб-скрейпинга, который загружает данные с 
нескольких веб-страниц параллельно. Используйте библиотеки requests и 
BeautifulSoup в сочетании с потоками для ускорения загрузки данных."""

#
# import requests
# from bs4 import BeautifulSoup
#
# # URL страницы, которую мы хотим спарсить
# url = 'http://quotes.toscrape.com'
#
# # Отправляем GET-запрос на указанный URL
# response = requests.get(url)
#
# # Проверяем, успешен ли запрос
# if response.status_code == 200:
#     # Создаем объект BeautifulSoup для парсинга HTML-кода
#     soup = BeautifulSoup(response.text, 'html.parser')
#
#     # Находим все элементы с классом 'quote'
#     quotes = soup.find_all(class_='quote')
#     print(quotes)
#
#     # Перебираем найденные элементы и выводим текст цитат и авторов
#     for quote in quotes:
#         text = quote.find(class_='text').get_text()
#         author = quote.find(class_='author').get_text()
#         print(f'Цитата: {text}\nАвтор: {author}\n')
# else:
#     print(f'Ошибка при запросе: {response.status_code}')