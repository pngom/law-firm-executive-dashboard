"""Business calculations independent of presentation."""


def executive_metrics(finance, matters):
    current = finance[finance.Year == finance.Year.max()]
    return {
        "collections": float(current.Collections.sum()),
        "realization": float(current.Realization.mean()),
        "profit": float(current.Profit.sum()),
        "active_matters": int((matters.Status == "Active").sum()),
    }


def money(amount):
    return f"${amount / 1_000_000:,.1f}M"
