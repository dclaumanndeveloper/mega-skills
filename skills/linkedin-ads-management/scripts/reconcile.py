"""Synthetic LinkedIn-to-CRM reconciliation. One campaign, cohort and currency."""
from decimal import Decimal, ROUND_HALF_UP
import json


def report(campaign, spend, forms, stages, wins):
    """Use integer minor units. Each deal has one preassigned primary lead."""
    if type(spend) is not int or spend < 0:
        raise ValueError("invalid spend")
    by_response, leads, deals = {}, set(), {}
    for source, ad, response, lead in forms:
        if source != campaign:
            continue
        if not all((ad, response, lead)):
            raise ValueError("missing attribution key")
        if by_response.setdefault(response, (ad, lead)) != (ad, lead):
            raise ValueError("conflicting form response")
        leads.add(lead)
    mql, sql = set(), set()
    for lead, stage in stages:
        if lead in leads:
            if stage == "MQL":
                mql.add(lead)
            elif stage == "SQL":
                sql.add(lead)
    for lead, deal, amount in wins:
        if lead not in leads:
            continue
        if not deal or type(amount) is not int or amount < 0:
            raise ValueError("invalid deal")
        if deals.setdefault(deal, (lead, amount)) != (lead, amount):
            raise ValueError("conflicting deal")
    revenue = sum(amount for _, amount in deals.values())

    def ratio(a, b):
        return str((Decimal(a) / b).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)) if b else None

    return dict(responses=len(by_response), leads=len(leads), mql=len(mql), sql=len(sql),
                wins=len(deals), revenue_minor=revenue, cpl_minor=ratio(spend, len(leads)),
                roas=ratio(revenue, spend))


if __name__ == "__main__":
    forms = [("c1", "ad1", "r1", "a"), ("c1", "ad2", "r2", "b")]
    stages = [("a", "MQL"), ("b", "MQL"), ("a", "SQL")]
    print(json.dumps(report("c1", 50000, forms + forms, stages, [("a", "sale1", 200000)])))
