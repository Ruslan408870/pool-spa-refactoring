import pytest

from discounts import age_discount, apply_promo
from models import Client
from service import BillingService
from storage import read_sales, save_sale
from strategies import get_ticket

billing = BillingService()
ADULT = Client(name="Али", age=30)


def test_single_pool_price_for_adult():
    sale = billing.sell_ticket(ADULT, "single_pool")
    assert sale.vat == pytest.approx(300)
    assert sale.total == pytest.approx(2800)


def test_combo_with_massage_and_promo():
    sale = billing.sell_ticket(ADULT, "combo", 1, ["massage"], "SPA2026")
    assert sale.total == pytest.approx(14756)
    assert sale.services == ["полотенце", "массаж"]


def test_child_under_seven_is_free():
    sale = billing.sell_ticket(Client(name="Дина", age=5), "single_pool")
    assert sale.total == 0


def test_monthly_discount_from_three_months():
    monthly = get_ticket("monthly")
    assert monthly.price(2) == pytest.approx(50_000)
    assert monthly.price(3) == pytest.approx(67_500)


def test_yearly_extra_months():
    yearly = get_ticket("yearly")
    assert yearly.price(12) == pytest.approx(240_000)
    assert yearly.price(14) == pytest.approx(280_000)


def test_vip_price_has_discount():
    assert get_ticket("vip").price(1) == pytest.approx(427_500)


@pytest.mark.parametrize(
    ("age", "expected"),
    [
        (0, 1.0),
        (6, 1.0),
        (7, 0.30),
        (17, 0.30),
        (18, 0.10),
        (24, 0.10),
        (25, 0.0),
        (59, 0.0),
        (60, 0.20),
    ],
)
def test_age_discount_boundaries(age, expected):
    assert age_discount(age) == expected


@pytest.mark.parametrize("age", [-1, 121])
def test_invalid_age_raises(age):
    with pytest.raises(ValueError, match="Неверный возраст"):
        age_discount(age)


def test_unknown_ticket_raises():
    with pytest.raises(ValueError, match="Неизвестный тип билета"):
        billing.sell_ticket(ADULT, "gold")


def test_zero_months_raises():
    with pytest.raises(ValueError, match="Срок"):
        billing.sell_ticket(ADULT, "monthly", 0)


def test_unknown_service_raises():
    with pytest.raises(ValueError, match="Нет такой услуги"):
        billing.sell_ticket(ADULT, "combo", 1, ["spa_deluxe"])


def test_friend_promo_never_goes_below_zero():
    assert apply_promo(1000, "FRIEND") == 0
    assert apply_promo(5000, "FRIEND") == 3000


def test_unknown_promo_changes_nothing():
    assert apply_promo(5000, "WRONG") == 5000


def test_services_only_sale():
    sale = billing.sell_services_only(ADULT, ["sauna", "locker"])
    assert sale.vat == pytest.approx(420)
    assert sale.total == pytest.approx(3920)


def test_services_are_not_shared_between_sales():
    billing.sell_ticket(ADULT, "combo", 1, ["massage"])
    second = billing.sell_ticket(ADULT, "combo")
    assert second.services == ["полотенце"]


def test_save_and_read_sales(tmp_path):
    path = tmp_path / "sales.txt"
    assert read_sales(path) == ""
    save_sale(billing.sell_ticket(ADULT, "combo"), path)
    assert "Али;30;combo;" in read_sales(path)
