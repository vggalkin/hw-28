#!/usr/bin/python3
# -*- coding: utf-8

class BankAccount:
    def __init__(self, account_number, owner_name, balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"✅ Счет {self.account_number}: Пополнение на {amount:.2f} руб. "
                  f"Новый баланс: {self.balance:.2f} руб.")
            return self.balance
        else:
            print(f"❌ Счет {self.account_number}: Сумма пополнения должна быть положительной")
            return self.balance

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"💰 Счет {self.account_number}: Снятие {amount:.2f} руб. "
                      f"Новый баланс: {self.balance:.2f} руб.")
                return self.balance
            else:
                print(f"⚠️  Счет {self.account_number}: Недостаточно средств! "
                      f"Доступно: {self.balance:.2f} руб., запрошено: {amount:.2f} руб.")
                return self.balance
        else:
            print(f"❌ Счет {self.account_number}: Сумма снятия должна быть положительной")
            return self.balance

    def get_balance(self):
        return self.balance

    def display_info(self):
        print(f"\n{'=' * 40}")
        print(f"🏦 Информация о счете:")
        print(f"   Номер счета: {self.account_number}")
        print(f"   Владелец: {self.owner_name}")
        print(f"   Баланс: {self.balance:.2f} руб.")
        print(f"{'=' * 40}")

print("=" * 50)
print("Создание банковских счетов")
print("=" * 50)

account1 = BankAccount("40817810000012345678", "Иван Петров", 10000.00)
account2 = BankAccount("40817810000087654321", "Мария Сидорова", 25000.50)
account3 = BankAccount("40817810000055556666", "Алексей Смирнов", 5000.75)

account1.display_info()
account2.display_info()
account3.display_info()

print("\n" + "=" * 50)
print("Демонстрация операций")
print("=" * 50)

print("\n--- Операции со счетом 1 (Иван Петров) ---")
account1.deposit(5000)  # Пополнение
account1.withdraw(3000)  # Снятие средств
account1.withdraw(15000)  # Попытка снять больше, чем есть

print("\n--- Операции со счетом 2 (Мария Сидорова) ---")
account2.deposit(10000)  # Пополнение
account2.withdraw(5000)  # Снятие средств
account2.withdraw(40000)  # Попытка снять больше, чем есть

print("\n--- Операции со счетом 3 (Алексей Смирнов) ---")
account3.deposit(2000)  # Пополнение
account3.withdraw(1000)  # Снятие средств
account3.withdraw(8000)  # Попытка снять больше, чем есть

print("\n" + "=" * 50)
print("Финальное состояние счетов")
print("=" * 50)
account1.display_info()
account2.display_info()
account3.display_info()

print("\n" + "=" * 50)
print("Дополнительные операции")
print("=" * 50)

accounts = [account1, account2, account3]

operations = [
    (account1, "deposit", 1500),
    (account2, "withdraw", 2000),
    (account3, "deposit", 3000),
    (account1, "withdraw", 500),
    (account2, "deposit", 750),
]

for account, operation, amount in operations:
    if operation == "deposit":
        account.deposit(amount)
    elif operation == "withdraw":
        account.withdraw(amount)

print("\n" + "=" * 50)
print("Итоговые балансы после всех операций")
print("=" * 50)
for account in accounts:
    print(f"Счет {account.account_number} ({account.owner_name}): {account.get_balance():.2f} руб.")
