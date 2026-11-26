class OrderService:
    """Сервіс бізнес-логіки для перевірки даних та розрахунку суми замовлення."""

    def calculate_total(self, amount_raw: str, discount_raw: str) -> float:
        # 1. Перевірка на порожні рядки та перетворення типів
        try:
            amount = float(str(amount_raw).strip().replace(",", "."))
            discount = float(str(discount_raw).strip().replace(",", "."))
        except ValueError:
            raise ValueError("Сума та знижка мають бути числовими значеннями!")

        # 2. Перевірка бізнес-правил (валідація)
        if amount < 0:
            raise ValueError("Сума покупки не може бути від'ємною!")

        if discount < 0 or discount > 100:
            raise ValueError("Знижка має бути в межах від 0% до 100%!")

        # 3. Обчислення підсумкової суми
        total = amount - (amount * (discount / 100))
        return round(total, 2)


# --- Демонстрація роботи сервісу БЕЗ GUI (вимоги 4 і 5) ---
if __name__ == "__main__":
    service = OrderService()

    print("=== Тестування OrderService без графічного інтерфейсу ===")

    # Ситуація 1: Звичайний розрахунок (1200 грн, знижка 10%)
    res1 = service.calculate_total("1200", "10")
    print(f"1. Звичайний розрахунок (1200 грн, 10%): до сплати {res1} грн")

    # Ситуація 2: Нульова знижка (500 грн, знижка 0%)
    res2 = service.calculate_total("500", "0")
    print(f"2. Нульова знижка (500 грн, 0%): до сплати {res2} грн")

    # Ситуація 3: Некоректні дані (знижка 120%)
    try:
        service.calculate_total("1200", "120")
    except ValueError as e:
        print(f"3. Некоректна знижка (120%): перехоплено помилку -> {e}")

    # Ситуація 4: Некоректні дані (від'ємна сума)
    try:
        service.calculate_total("-300", "15")
    except ValueError as e:
        print(f"4. Від'ємна сума (-300 грн): перехоплено помилку -> {e}")
