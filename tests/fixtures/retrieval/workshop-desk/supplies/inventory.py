from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Stock:
    quantity: int


def apply(current: Stock, adjustment: int) -> Stock:
    return replace(current, quantity=current.quantity + adjustment)
