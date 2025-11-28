from abc import ABC, abstractmethod


class Bank(ABC):
    @abstractmethod
    def credit(self, amount: int) -> int:
        pass

    @abstractmethod
    def debit(self, amount: int) -> int:
        pass


class Banking(Bank):
    def __init__(self) -> None:
        self.balance = 0

    def credit(self, amount: int) -> int:
        assert isinstance(amount, int)
        assert amount > 0

        self.balance += amount
        return self.balance

    def debit(self, amount: int) -> int:
        assert isinstance(amount, int)
        assert amount > 0

        self.balance -= amount
        return self.balance
