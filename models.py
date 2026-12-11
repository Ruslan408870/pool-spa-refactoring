from dataclasses import dataclass


@dataclass(frozen=True)
class Client:
    name: str
    age: int


@dataclass(frozen=True)
class Sale:
    client: Client
    ticket: str
    services: list[str]
    vat: float
    total: float
