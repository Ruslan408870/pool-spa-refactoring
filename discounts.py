MAX_AGE = 120
VAT_RATE = 0.12

# (возраст меньше, чем..., размер скидки)
AGE_DISCOUNTS = [
    (7, 1.0),
    (18, 0.30),
    (25, 0.10),
    (60, 0.0),
]
SENIOR_DISCOUNT = 0.20

# код услуги: (название, цена)
SERVICES = {
    "massage": ("массаж", 8_000),
    "sauna": ("сауна", 3_000),
    "locker": ("шкафчик", 500),
}

PROMO_PERCENT = {"SPA2026": 0.15}
PROMO_FIXED = {"FRIEND": 2_000}


def age_discount(age: int) -> float:
    if age < 0 or age > MAX_AGE:
        raise ValueError(f"Неверный возраст: {age}")
    for limit, discount in AGE_DISCOUNTS:
        if age < limit:
            return discount
    return SENIOR_DISCOUNT


def apply_age_discount(amount: float, age: int) -> float:
    return amount - amount * age_discount(age)


def get_service(code: str) -> tuple[str, int]:
    if code not in SERVICES:
        raise ValueError(f"Нет такой услуги: {code}")
    return SERVICES[code]


def apply_promo(total: float, promo: str) -> float:
    if promo in PROMO_PERCENT:
        return total - total * PROMO_PERCENT[promo]
    if promo in PROMO_FIXED:
        return max(total - PROMO_FIXED[promo], 0)
    return total


def calc_vat(total: float) -> float:
    return total * VAT_RATE
