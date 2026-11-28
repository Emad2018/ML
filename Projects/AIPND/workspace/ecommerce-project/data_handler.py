class Transaction:
    def __init__(self, transaction_id, amount, region, date):
        self._id = transaction_id
        self._amount = amount
        self._date = date
        self._region = region

    def __repr__(self):
        return self.get_details()

    def get_details(self):
        return f"[T{self._id:03d}] Amount: {self._amount} | Region: {self._region} | Date: {self._date}"


class InternationalTransaction(Transaction):
    def __init__(self, transaction_id, amount, region, date, currency):
        super().__init__(transaction_id, amount, region, date)
        self._currency = currency

    def get_details(self):
        return f"[T{self._id:03d}] Amount: {self._amount} | Region: {self._region} | Date: {self._date} | Currency: {self._currency}"


print(Transaction(1, 250, "Cairo", "2025-01-15"))
print(InternationalTransaction(2, 300, "London", "2025-01-16", "USD"))
