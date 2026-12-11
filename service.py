from discounts import apply_age_discount, apply_promo, calc_vat, get_service
from models import Client, Sale
from strategies import get_ticket

DEFAULT_SERVICES = ["полотенце"]
SERVICES_ONLY_LABEL = "services"


def calc_services(age: int, codes: list[str]) -> tuple[list[str], float]:
    names: list[str] = []
    total = 0.0
    for code in codes:
        name, price = get_service(code)
        names.append(name)
        total += price
    return names, apply_age_discount(total, age)


class BillingService:
    def sell_ticket(
        self,
        client: Client,
        ticket: str,
        months: int = 1,
        service_codes: list[str] | None = None,
        promo: str = "",
    ) -> Sale:
        strategy = get_ticket(ticket)
        if strategy.needs_months and months <= 0:
            raise ValueError("Срок должен быть больше нуля")

        ticket_price = apply_age_discount(strategy.price(months), client.age)
        names, services_price = calc_services(client.age, service_codes or [])

        total = apply_promo(ticket_price + services_price, promo)
        vat = calc_vat(total)
        return Sale(
            client=client,
            ticket=ticket,
            services=[*DEFAULT_SERVICES, *names],
            vat=vat,
            total=total + vat,
        )

    def sell_services_only(self, client: Client, service_codes: list[str]) -> Sale:
        names, services_price = calc_services(client.age, service_codes)
        vat = calc_vat(services_price)
        return Sale(
            client=client,
            ticket=SERVICES_ONLY_LABEL,
            services=names,
            vat=vat,
            total=services_price + vat,
        )
