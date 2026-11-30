stock = {
    "кофе": 5,
    "чай": 8,
    "сахар": 3,
}

orders = [
    {"product": "кофе", "quantity": 2},
    {"product": "сахар", "quantity": 4},
    {"product": "молоко", "quantity": 1},
    {"product": "кофе", "quantity": 3},
    {"product": "кофе", "quantity": 1},
]



def process_oreders(stock, orders):
    """Рассчитываем заказы и оновляем остатки"""
    remaining_stock = stock.copy()
    statuses = []

    for order in orders:
        product = order['product']
        quantity = order['quantity']

        if not product in remaining_stock:
            statuses.append('Товар не найден')
        else:
            if quantity > remaining_stock[product]:
                statuses.append('Недостаточно товара')
            else:
                remaining_stock[product] -= quantity
                statuses.append('Выполнен')

    return {
        'stock': remaining_stock, 
        'statuses': statuses
        }


print(process_oreders(stock, orders))



