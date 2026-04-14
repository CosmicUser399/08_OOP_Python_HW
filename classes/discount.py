class Discount:
    """
    Класс Discount

    Этот класс представляет скидку в интернет-магазине.

    Метод __init__:
        Конструктор инициализирует объект Discount с двумя атрибутами:
            description (описание скидки: сезонная, промокод и т.п.) и
            discount_percent (размер скидки в процентах).
        Пример: discount1 = Discount("Сезонная", 10) создаст скидку с описанием "Сезонная" и размером 10%.

    Метод __repr__:
        Возвращает строковое представление объекта, чтобы его можно было удобно вывести для разработчика (в целях отладки) с помощью print.
        Пример: print(repr(discount1)) выведет "Discount(Сезонная, 10)".

    Метод __str__:
        Возвращает строковое представление объекта, чтобы его можно было удобно вывести для пользователя с помощью print.
        Пример: print(str(discount1)) выведет "Скидка (Описание: Сезонная, Размер: 10%)".
    """
    
    def __init__(self, description: str, discount_percent: int):
        self.description = description
        self.discount_percent = discount_percent
        
    def __repr__(self):
        return f"Discount({self.description}, {self.discount_percent})"
    
    def __str__(self):
        return f"Скидка (Описание: {self.description}, Размер: {self.discount_percent}%)"
    
    @staticmethod
    def calculate_discounted_order_price(order_price, discount_percent):
        return order_price * (1 - discount_percent/100)