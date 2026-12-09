from workshops.roster import Reservation, apply as set_seats


def submit_change(current: Reservation, fields: dict[str, str]) -> Reservation:
    return set_seats(current, int(fields["revision"]), int(fields["seats"]))
