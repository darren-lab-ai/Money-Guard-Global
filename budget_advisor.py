import math


CATEGORIES = (
    "Housing",
    "Food",
    "Transport",
    "Utilities",
    "Health",
    "Education",
    "Debt",
    "Savings",
    "Entertainment",
    "Other",
)
NEEDS = {"Housing", "Food", "Transport", "Utilities", "Health", "Education", "Debt"}
WANTS = {"Entertainment", "Other"}


def create_budget_advice(monthly_income, budgets, spending, day, days_in_month, currency=""):
    if not math.isfinite(monthly_income) or monthly_income <= 0:
        return "Enter your monthly take-home income to build a useful plan."

    unit=f" {currency}" if currency else ""
    needs_budget = sum(budgets.get(category, 0) for category in NEEDS)
    wants_budget = sum(budgets.get(category, 0) for category in WANTS)
    savings_budget = budgets.get("Savings", 0)
    allocated = sum(budgets.values())
    lines = [
        "Offline budget coach",
        f"Income: {monthly_income:,.2f}{unit}",
        f"Starting guide: needs <= {monthly_income * 0.50:,.2f}{unit}, "
        f"wants <= {monthly_income * 0.30:,.2f}{unit}, "
        f"savings goal >= {monthly_income * 0.20:,.2f}{unit}.",
    ]

    if not budgets:
        lines.append("Set category limits to get spending alerts.")
    if allocated > monthly_income:
        lines.append(
            f"Your limits exceed income by {allocated - monthly_income:,.2f}{unit}; "
            "reduce or reprioritize them."
        )
    else:
        lines.append(f"Unallocated income: {monthly_income - allocated:,.2f}{unit}.")
    if needs_budget > monthly_income * 0.50:
        lines.append("Needs exceed the 50% guide; review essential costs where possible.")
    if wants_budget > monthly_income * 0.30:
        lines.append("Wants exceed the 30% guide; consider lowering flexible limits.")
    if savings_budget < monthly_income * 0.20:
        lines.append("Your savings limit is below 20%; increase it if your essentials allow.")

    month_progress = min(max((day - 1) / max(days_in_month, 1), 0), 1)
    for category in CATEGORIES:
        limit = budgets.get(category, 0)
        spent = spending.get(category, 0)
        if limit <= 0 or spent <= 0:
            continue
        if spent > limit:
            lines.append(f"{category}: over limit by {spent - limit:,.2f}{unit}.")
        elif month_progress < 1 and spent / limit > month_progress + 0.15:
            lines.append(
                f"{category}: spending is ahead of the month; "
                f"{limit - spent:,.2f}{unit} remains."
            )

    if len(lines) == 3:
        lines.append("Your plan is within the basic guide so far; keep tracking spending.")
    return "\n".join(lines)
