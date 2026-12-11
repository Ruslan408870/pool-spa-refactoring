from abc import ABC, abstractmethod

SINGLE_POOL_PRICE = 2_500
SINGLE_SPA_PRICE = 6_000
COMBO_PRICE = 7_500

MONTHLY_PRICE = 25_000
MONTHLY_DISCOUNT_FROM_MONTHS = 3
MONTHLY_DISCOUNT = 0.10

YEARLY_PRICE = 240_000
YEARLY_BASE_MONTHS = 12
YEARLY_EXTRA_MONTH_PRICE = 20_000

VIP_PRICE = 450_000
VIP_DISCOUNT = 0.05


class TicketStrategy(ABC):
    needs_months = False

    @abstractmethod
    def price(self, months: int = 1) -> float:
        raise NotImplementedError


class FixedPrice(TicketStrategy):
    def __init__(self, amount: float) -> None:
        self.amount = amount

    def price(self, months: int = 1) -> float:
        return self.amount


class MonthlyPrice(TicketStrategy):
    needs_months = True

    def price(self, months: int = 1) -> float:
        total = MONTHLY_PRICE * months
        if months >= MONTHLY_DISCOUNT_FROM_MONTHS:
            total -= total * MONTHLY_DISCOUNT
        return total


class YearlyPrice(TicketStrategy):
    needs_months = True

    def price(self, months: int = 1) -> float:
        total = YEARLY_PRICE
        if months > YEARLY_BASE_MONTHS:
            total += (months - YEARLY_BASE_MONTHS) * YEARLY_EXTRA_MONTH_PRICE
        return total


class VipPrice(TicketStrategy):
    needs_months = True

    def price(self, months: int = 1) -> float:
        total = VIP_PRICE * months
        return total - total * VIP_DISCOUNT


TICKETS: dict[str, TicketStrategy] = {
    "single_pool": FixedPrice(SINGLE_POOL_PRICE),
    "single_spa": FixedPrice(SINGLE_SPA_PRICE),
    "combo": FixedPrice(COMBO_PRICE),
    "monthly": MonthlyPrice(),
    "yearly": YearlyPrice(),
    "vip": VipPrice(),
}


def get_ticket(name: str) -> TicketStrategy:
    if name not in TICKETS:
        raise ValueError(f"Неизвестный тип билета: {name}")
    return TICKETS[name]
