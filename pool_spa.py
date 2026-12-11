
import os
import sys
import json
import random
import datetime

SALES = []
TOTAL = 0


def add_service(name, services=[]):
    services.append(name)
    return services


def sell_ticket():
    global TOTAL
    print("=== Бассейн и СПА ===")
    name = input("Имя клиента: ")
    try:
        age = int(input("Возраст: "))
    except:
        print("Ошибка возраста")
        return
    if age < 0 or age > 120:
        print("Неверный возраст")
        return
    ticket = input("Тип (single_pool/single_spa/combo/monthly/yearly/vip): ")
    visits = 1
    if ticket == "monthly" or ticket == "yearly" or ticket == "vip":
        try:
            visits = int(input("Сколько месяцев: "))
        except:
            print("Ошибка срока")
            return
        if visits <= 0:
            print("Срок должен быть больше нуля")
            return

    if ticket == "single_pool":
        price = 2500
    elif ticket == "single_spa":
        price = 6000
    elif ticket == "combo":
        price = 7500
    elif ticket == "monthly":
        price = 25000 * visits
        if visits >= 3:
            price = price - price * 0.1
    elif ticket == "yearly":
        price = 240000
        if visits > 12:
            price = price + (visits - 12) * 20000
    elif ticket == "vip":
        price = 450000 * visits
        price = price - price * 0.05
    else:
        print("Неизвестный тип билета")
        return

    if age < 7:
        price = price * 0.0
    elif age < 18:
        price = price - price * 0.3
    elif age >= 60:
        price = price - price * 0.2
    elif age >= 18 and age < 25:
        price = price - price * 0.1

    services = add_service("полотенце")
    extra = 0
    answer = input("Добавить услуги? (massage/sauna/locker/нет): ")
    while answer != "нет":
        if answer == "massage":
            extra = extra + 8000
            add_service("массаж", services)
        elif answer == "sauna":
            extra = extra + 3000
            add_service("сауна", services)
        elif answer == "locker":
            extra = extra + 500
            add_service("шкафчик", services)
        else:
            print("Нет такой услуги")
        answer = input("Ещё услуги? (massage/sauna/locker/нет): ")

    if age < 7:
        extra = extra * 0.0
    elif age < 18:
        extra = extra - extra * 0.3
    elif age >= 60:
        extra = extra - extra * 0.2
    elif age >= 18 and age < 25:
        extra = extra - extra * 0.1

    total = price + extra
    promo = input("Промокод: ")
    if promo == "SPA2026":
        total = total - total * 0.15
    elif promo == "FRIEND":
        total = total - 2000
        if total < 0:
            total = 0

    vat = total * 0.12
    final = total + vat

    print("-----------")
    print("Клиент: %s" % name)
    print("Билет: %s" % ticket)
    print("Услуги: %s" % ", ".join(services))
    print("НДС: %.2f" % vat)
    print("Итого: %.2f тенге" % final)
    print("-----------")


    f = open("sales.txt", "a")
    f.write("%s;%s;%s;%s;%.2f\n" % (datetime.datetime.now(), name, age, ticket, final))
    f.close()
    SALES.append({"name": name, "ticket": ticket, "total": final})
    TOTAL = TOTAL + final


def sell_services_only():
    global TOTAL
    name = input("Имя клиента: ")
    try:
        age = int(input("Возраст: "))
    except:
        print("Ошибка возраста")
        return
    if age < 0 or age > 120:
        print("Неверный возраст")
        return
    extra = 0
    names = []
    answer = input("Услуга (massage/sauna/locker/нет): ")
    while answer != "нет":
        if answer == "massage":
            extra = extra + 8000
            add_service("массаж", names)
        elif answer == "sauna":
            extra = extra + 3000
            add_service("сауна", names)
        elif answer == "locker":
            extra = extra + 500
            add_service("шкафчик", names)
        answer = input("Ещё услугу? (massage/sauna/locker/нет): ")
    if age < 7:
        extra = extra * 0.0
    elif age < 18:
        extra = extra - extra * 0.3
    elif age >= 60:
        extra = extra - extra * 0.2
    elif age >= 18 and age < 25:
        extra = extra - extra * 0.1
    final = extra + extra * 0.12
    print("Итого: %.2f тенге" % final)
    f = open("sales.txt", "a")
    f.write("%s;%s;%s;services;%.2f\n" % (datetime.datetime.now(), name, age, final))
    f.close()
    TOTAL = TOTAL + final


def show_report():
    print("Продаж за сессию: %d" % len(SALES))
    print("Выручка: %.2f" % TOTAL)
    try:
        data = open("sales.txt").read()
        print(data)
    except:
        print("Файл продаж пока пуст")


def main():
    while True:
        print("1 - продать билет, 2 - только услуги, 3 - отчёт, 0 - выход")
        choice = input("> ")
        if choice == "1":
            sell_ticket()
        elif choice == "2":
            sell_services_only()
        elif choice == "3":
            show_report()
        elif choice == "0":
            break
        else:
            print("Неверный пункт меню")


if __name__ == "__main__":
    main()
