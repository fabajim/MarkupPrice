from decimal import Decimal

def calculate_markup_price(
    price: Decimal, 
    units: Decimal, 
    markup: Decimal) -> tuple[str, str]:

    cost = price / units
    percent_markup = markup / Decimal("100")

    markup_price = (cost * percent_markup) + cost

    formatted_cost = "{:.2f}".format(cost)
    formatted_price = "{:.2f}".format(markup_price)

    return formatted_cost, formatted_price