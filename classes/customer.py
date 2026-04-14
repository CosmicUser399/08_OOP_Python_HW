class Customer:
    """
    Класс Customer

    Этот класс представляет клиента в интернет-магазине.

    Метод __init__:
        Конструктор инициализирует объект Customer с двумя атрибутами: name (имя клиента) и orders (список заказов клиента).
        Пример: customer1 = Customer("Иван", [order1, order2]) создаст клиента с именем "Иван" и заказами order1, order2.

    Метод __repr__:
        Возвращает строковое представление объекта, чтобы его можно было удобно вывести для разработчика (в целях отладки) с помощью print.
        Пример: print(repr(customer1)) выведет "Customer(Иван, [order1, order2])".

    Метод __str__:
        Возвращает строковое представление объекта, чтобы его можно было удобно вывести для пользователя с помощью print.
        Пример: print(str(customer1)) выведет "Клиент (Имя: Иван, Заказы: [order1, order2])".
    """
    
    def __init__(self, name: str, orders: list):
        self.name = name
        self.orders = orders
    
    def __repr__(self):
        # Для отладки (для разработчика)
        return f"Customer({self.name}, {self.orders})"
        
    def __str__(self):
        # Для пользователя
        #print(f"Клиент (Имя={self.name}, Заказы = {self.orders}")
        return f"Клиент (Имя: {self.name}, Заказы: {self.orders})"