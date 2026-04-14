# Пример использования статических методов и методов класса в интернет-магазине
# Предположим, у нас есть интернет-магазин с классом Product, который представляет товар, и классом Order, который представляет заказ. 
# Мы будем использовать статические методы для расчета скидок и методы класса для подсчета общего количества заказов.

from classes.order import Order
from classes.product import Product
from classes.customer import Customer
from classes.discount import Discount

# Создаем продукты
print("1. Создание продуктов:\n")
product1 = Product("Laptop", 50000)
product2 = Product("Smartphone", 30000)
print(product1)
print(product2)
#print("product1 < product2:", product1 < product2)

# Создаем заказы
print("\n2. Создание заказов:\n")
order1 = Order([product1])
order2 = Order([product2, product1])
order3 = Order([product2])

# Выводим информацию о заказах
print(order1)  # Вывод: Заказ (Общая цена = 1000)
print(order2)  # Вывод: Заказ (Общая цена = 1500)
print(order3)  # Вывод: Заказ (Общая цена = 500)
#print(repr(order3))

print("\n3. Создание клиентов и добавление к ним заказов:\n")
customer1 = Customer("Иван", [order1])
customer2 = Customer("Анна", [order2, order3])

print(customer1)
print(customer2)
#print(repr(customer2))

print("\n4. Создание скидок:\n")

discount1 = Discount("Сезонная", 10)
discount2 = Discount("Промокод", 20)

print(discount1)
print(discount2)


# Выводим общее количество заказов
print("\n5. Общее количество всех заказов и общая сумма всех заказов для всех клиентов:\n")
print(f"Всего заказов: {Order.total_orders()}")  # Вывод: Всего заказов: 2
print(f"Полная цена: {Order.total_price_all()}")  # Вывод: Всего заказов: 2


# Применение скидок к заказам
print("\n6. Применение скидок к заказам:\n")
discounted_order1_price = Discount.calculate_discounted_order_price(order1.total_price(), discount2.discount_percent)
print(f"Сниженная цена на заказ \"{order1}\" со скидкой \"{discount2}\": {discounted_order1_price}")

discounted_order2_price = Discount.calculate_discounted_order_price(order2.total_price(), discount1.discount_percent)
print(f"Сниженная цена на заказ \"{order2}\" со скидкой \"{discount1}\": {discounted_order2_price}")



"""
Создание продуктов:

    product1 создается с названием "Laptop" и ценой 1000.
    product2 создается с названием "Smartphone" и ценой 500.

Расчет цены с учетом скидки:

    Рассчитывается цена product1 с 10% скидкой. Результат: 900.0.
    print(f"Discounted price of {product1.name}: {discounted_price}") выводит: Discounted price of Laptop: 900.0.

Создание заказов:

    order1 создается с одним товаром product1.
    order2 создается с двумя товарами: product1 и product2.

Общее количество заказов:

    Order.total_orders() возвращает 2, так как были созданы два заказа.
    print(f"Total orders: {Order.total_orders()}") выводит: Total orders: 2.

Информация о заказах:

    print(order1) выводит: Order(total_price=1000), так как в order1 только один товар product1 с ценой 1000.
    print(order2) выводит: Order(total_price=1500), так как в order2 два товара: product1 и product2 с общей ценой 1500.
"""