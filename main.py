from discounts import SERVICES
from models import Client, Sale
from service import BillingService
from storage import read_sales, save_sale
from strategies import TICKETS, get_ticket

STOP_WORD = "нет"
MENU = "1 - продать билет, 2 - только услуги, 3 - отчёт, 0 - выход"

billing = BillingService()


def ask_int(prompt: str, error: str) -> int:
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError(error) from None


def ask_client() -> Client:
    name = input("Имя клиента: ")
    age = ask_int("Возраст: ", "Возраст должен быть числом")
    return Client(name=name, age=age)


def ask_services() -> list[str]:
    codes: list[str] = []
    options = "/".join(SERVICES)
    answer = input(f"Услуга ({options}/{STOP_WORD}): ")
    while answer != STOP_WORD:
        if answer in SERVICES:
            codes.append(answer)
        else:
            print("Нет такой услуги")
        answer = input(f"Ещё услугу? ({options}/{STOP_WORD}): ")
    return codes


def print_receipt(sale: Sale) -> None:
    print("-----------")
    print(f"Клиент: {sale.client.name}")
    print(f"Билет: {sale.ticket}")
    print(f"Услуги: {', '.join(sale.services)}")
    print(f"НДС: {sale.vat:.2f}")
    print(f"Итого: {sale.total:.2f} тенге")
    print("-----------")


def finish_sale(sale: Sale, sales: list[Sale]) -> None:
    print_receipt(sale)
    save_sale(sale)
    sales.append(sale)


def sell_ticket_flow(sales: list[Sale]) -> None:
    print("=== Бассейн и СПА ===")
    client = ask_client()
    ticket = input(f"Тип ({'/'.join(TICKETS)}): ")
    months = 1
    if get_ticket(ticket).needs_months:
        months = ask_int("Сколько месяцев: ", "Срок должен быть числом")
    codes = ask_services()
    promo = input("Промокод: ")
    sale = billing.sell_ticket(client, ticket, months, codes, promo)
    finish_sale(sale, sales)


def sell_services_flow(sales: list[Sale]) -> None:
    client = ask_client()
    codes = ask_services()
    sale = billing.sell_services_only(client, codes)
    finish_sale(sale, sales)


def show_report(sales: list[Sale]) -> None:
    print(f"Продаж за сессию: {len(sales)}")
    print(f"Выручка: {sum(sale.total for sale in sales):.2f}")
    report = read_sales()
    print(report if report else "Файл продаж пока пуст")


def main() -> None:
    sales: list[Sale] = []
    actions = {
        "1": sell_ticket_flow,
        "2": sell_services_flow,
        "3": show_report,
    }
    while True:
        print(MENU)
        choice = input("> ")
        if choice == "0":
            break
        action = actions.get(choice)
        if action is None:
            print("Неверный пункт меню")
            continue
        try:
            action(sales)
        except ValueError as error:
            print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
