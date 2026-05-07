import logging

logging.basicConfig(level=logging.ERROR)

try:
    number = int(input("Введіть число: "))
    result = 10 / number
    print(result)

except Exception as e:
    logging.error(f"Сталася помилка: {e}")