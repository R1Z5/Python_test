expenses = [
    {"category": "продукты", "amount": 1800},
    {"category": "транспорт", "amount": 350},
    {"category": "кафе", "amount": 700},
    {"category": "продукты", "amount": 1200},
    {"category": "транспорт", "amount": 250},
]


def sum_expenses(expenses):
    """Сумма расчета расходов"""
    totals = {}

    for expense in expenses:
        category = expense['category']
        amount = expense['amount']
        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount
    
    return totals



print('продукты' in sum_expenses(expenses))