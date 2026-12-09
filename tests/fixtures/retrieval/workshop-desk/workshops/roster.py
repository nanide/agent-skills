from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Reservation:
    revision: int
    seats: int


def apply(current: Reservation, revision: int, seats: int) -> Reservation:
    if revision != current.revision:
        return current
    return replace(current, revision=current.revision + 1, seats=seats)
