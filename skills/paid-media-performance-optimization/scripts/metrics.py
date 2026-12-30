"""Calculate one aligned aggregate without combining channels or currencies."""
import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import json


def metrics(spend, clicks=None, conversions=None, revenue=None, cost=None, customers=None):
    def amount(value):
        if value is None:
            return None
        number = Decimal(str(value))
        if not number.is_finite() or not 0 <= number < 10**15:
            raise ValueError("expected a finite nonnegative amount below 10^15")
        if number and number.as_tuple().exponent < -6:
            raise ValueError("at most six decimal places")
        return number

    def ratio(a, b):
        if a is None or not b:
            return None
        return str((a / b).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

    spend, revenue, cost = map(amount, (spend, revenue, cost))
    for count in (clicks, conversions, customers):
        if count is not None and (type(count) is not int or count < 0):
            raise ValueError("expected nonnegative counts")
    return dict(CPC=ratio(spend, clicks), CPA=ratio(spend, conversions),
                ROAS=ratio(revenue, spend), CAC=ratio(cost, customers))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spend", required=True)
    parser.add_argument("--revenue")
    parser.add_argument("--cost", help="total acquisition cost")
    for name in ("clicks", "conversions", "customers"):
        parser.add_argument("--" + name, type=int)
    try:
        print(json.dumps(metrics(**vars(parser.parse_args()))))
    except (InvalidOperation, ValueError) as exc:
        parser.error(str(exc))
