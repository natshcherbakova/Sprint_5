from random import randint, choice


class ExistingUser:
    email = "testkot-yndx@yandex.ru"
    password = "13@Ser"


class RandomData:
    # уникальный email для регистрации
    @staticmethod
    def generate_email():
        return f"test{randint(100000, 999999)}@yandex.ru"

    # уникальный некорректный email
    @staticmethod
    def generate_invalid_email():
        return f"test{randint(100000, 999999)}"

    # уникальный пароль
    @staticmethod
    def generate_password():
        return f"{randint(1000, 9999)}@Ser"

    # название объявления
    listing_title = f"Тестовое объявление {randint(1000, 9999)}"

    # описание объявления
    listing_description = f"Описание тестового товара {randint(1000, 9999)}"

    # стоимость — числовое значение
    listing_price = randint(100, 99999)

    # случайная категория
    category = choice(["Авто", "Книги", "Садоводство", "Хобби", "Технологии"])

    # случайный город
    city = choice(
        [
            "Москва",
            "Санкт-Петербург",
            "Новосибирск",
            "Екатеринбург",
            "Нижний Новгород",
            "Казань",
        ]
    )
