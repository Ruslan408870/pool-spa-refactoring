import argparse
import sys

from discounts import SERVICES
from main import print_receipt
from models import Client, Sale
from service import BillingService
from storage import read_sales, save_sale
from strategies import TICKETS

billing = BillingService()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Бассейн и СПА: касса из командной строки"
    )
    commands = parser.add_subparsers(dest="command", required=True)

    ticket = commands.add_parser("ticket", help="продать билет")
    ticket.add_argument("--name", required=True, help="имя клиента")
    ticket.add_argument("--age", required=True, type=int, help="возраст клиента")
    ticket.add_argument("--ticket", required=True, choices=list(TICKETS))
    ticket.add_argument("--months", type=int, default=1, help="срок в месяцах")
    ticket.add_argument(
        "--service", action="append", default=[], choices=list(SERVICES)
    )
    ticket.add_argument("--promo", default="", help="промокод")

    services = commands.add_parser("services", help="продать только услуги")
    services.add_argument("--name", required=True, help="имя клиента")
    services.add_argument("--age", required=True, type=int, help="возраст клиента")
    services.add_argument(
        "--service", action="append", required=True, choices=list(SERVICES)
    )

    commands.add_parser("report", help="показать все продажи из sales.txt")
    return parser


def finish(sale: Sale) -> None:
    print_receipt(sale)
    save_sale(sale)


def run(args: argparse.Namespace) -> None:
    if args.command == "report":
        print(read_sales() or "Файл продаж пока пуст")
        return
    client = Client(name=args.name, age=args.age)
    if args.command == "ticket":
        sale = billing.sell_ticket(
            client, args.ticket, args.months, args.service, args.promo
        )
    else:
        sale = billing.sell_services_only(client, args.service)
    finish(sale)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        run(args)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
