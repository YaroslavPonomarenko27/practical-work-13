import tkinter as tk
from tkinter import messagebox
from order_service import OrderService

class OrderApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Розрахунок замовлення")
        # Збільшений розмір вікна: 520 пікселів завширшки та 340 заввишки
        self.root.geometry("520x340")

        # Підключаємо окремий сервіс бізнес-логіки
        self.service = OrderService()

        # Загальні налаштування шрифту
        main_font = ("Arial", 12)

        # Поле «Сума»
        tk.Label(root, text="Сума покупки (грн):", font=main_font).pack(pady=(25, 5))
        self.entry_amount = tk.Entry(root, width=32, justify="center", font=main_font)
        self.entry_amount.pack(ipady=4)

        # Поле «Знижка»
        tk.Label(root, text="Знижка (%):", font=main_font).pack(pady=(15, 5))
        self.entry_discount = tk.Entry(root, width=32, justify="center", font=main_font)
        self.entry_discount.pack(ipady=4)

        # Кнопка «Розрахувати»
        tk.Button(
            root,
            text="Розрахувати",
            command=self.on_calculate_click,
            width=22,
            height=1,
            font=("Arial", 12, "bold"),
            bg="#d4efdf"
        ).pack(pady=25)

        # Мітка для виведення результату
        self.label_result = tk.Label(root, text="До сплати: —", font=("Arial", 14, "bold"))
        self.label_result.pack()

    def on_calculate_click(self):
        """Обробник кнопки: тільки передає дані в сервіс і показує відповідь."""
        amount_text = self.entry_amount.get()
        discount_text = self.entry_discount.get()

        try:
            total = self.service.calculate_total(amount_text, discount_text)
            self.label_result.config(text=f"До сплати: {total} грн", fg="#1e8449")
        except ValueError as error:
            self.label_result.config(text="До сплати: помилка вводу", fg="#c0392b")
            messagebox.showerror("Помилка", str(error))


if __name__ == "__main__":
    root = tk.Tk()
    app = OrderApp(root)
    root.mainloop()
