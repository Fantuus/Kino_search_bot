product_basic = f'Картошка 10 20 30 /potato\n' \
       f'Рис 3 2 1 /xyis\n' \
       f'Молоко 1 2 3 /milk\n' \
       f'Вода 1 2 30 /water\n' \
       f'Хлеб 1 20 3 /bread\n' \
       f'Сыр 10 2 3 /cheesee\n' \
       f'Яйцо 1 20 30 /egg\n' \
       f'Котлета 10 2 30 /xyeta\n' \
       f'Смузи 10 20 3 /xyuzi'

async def find_comands_in_products(product_basic: str) -> set:
    product_basic = product_basic.split('\n')
    product_basic_commands = set()
    for prod in product_basic:
        if prod == '':
            continue
        prod = prod.split()
        if prod[-1] in product_basic_commands:
            print(prod[-1], ' ПОВТОРЯЕТСЯ В БАЗОВОМ СПИСКЕ')
        product_basic_commands.add(prod[-1])
    return product_basic_commands


def find_comands_in_products_synchron(product_basic: str):
    product_basic = product_basic.split('\n')
    product_basic_commands = set()
    for prod in product_basic:
        if prod == '':
            continue
        prod = prod.split()
        if prod[-1] in product_basic_commands:
            print(prod[-1], ' ПОВТОРЯЕТСЯ В БАЗОВОМ СПИСКЕ')
        product_basic_commands.add(prod[-1])
    return product_basic_commands

product_basic_commands = find_comands_in_products_synchron(product_basic)
