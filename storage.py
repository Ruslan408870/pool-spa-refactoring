from datetime import datetime
from pathlib import Path

from models import Sale

SALES_FILE = Path("sales.txt")


def save_sale(sale: Sale, path: Path = SALES_FILE) -> None:
    line = (
        f"{datetime.now()};{sale.client.name};{sale.client.age};"
        f"{sale.ticket};{sale.total:.2f}\n"
    )
    with path.open("a", encoding="utf-8") as file:
        file.write(line)


def read_sales(path: Path = SALES_FILE) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""
